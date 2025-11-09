import os

os.environ["CUDA_VISIBLE_DEVICES"]=""
os.environ["OMP_NUM_THREADS"]="1"
os.environ["MKL_NUM_THREADS"]="1"
os.environ["TOKENIZERS_PARALLELISM"]="false"
os.environ["TORCH_USE_CUDA_DSA"]="1"
os.environ["PYTORCH_JIT"]="0"

import torch
torch.backends.cudnn.benchmark = False
torch.cuda.is_available = lambda: False
device = torch.device("cpu")

import gradio as gr
import torch
import cv2
import numpy as np
from PIL import Image, ImageEnhance
from ultralytics import YOLO
import requests
import base64
from io import BytesIO
import json
import csv
import tempfile
import shutil
import importlib.util
import re
import random
from collections import OrderedDict
from dict import getfuletype,getocrmapping,getmonths,getcolors,getcities
import difflib
from openai import OpenAI
import traceback


# ---------------------------
# LOADING PROMPTS FROM PY FILES
# ---------------------------
def load_prompts(file_path):
    """
    Load prompts from a given Python file.
    The Python file should define variables with multiline strings.
    Returns a dictionary with variable names as keys.
    """
    try:
        spec = importlib.util.spec_from_file_location("prompts_module", file_path)
        prompts_module = importlib.util.module_from_spec(spec)
        spec.loader.exec_module(prompts_module)
        prompts = {key: getattr(prompts_module, key)
                   for key in dir(prompts_module)
                   if not key.startswith("__")}
        return prompts
    except Exception as e:
        print(f"Error loading prompts from {file_path}: {str(e)}")
        return {}

# ---------------------------
# YOLO MODEL INITIALIZATION
# ---------------------------
# Change paths if needed, here we assume files reside in the working directory
device = "cpu"
model_classification = YOLO("./doc_classify.pt")
model_classification.to(device)
model_orientation = YOLO("./orientation_correction.pt")
model_orientation.to(device)
model_patch_front = YOLO("./patch_front.pt")
model_patch_front.to(device)
model_patch_bexp1 = YOLO("./patch_bexp1.pt")
model_patch_bexp1.to(device)
model_patch_bexp2 = YOLO("./patch_bexp2.pt")
model_patch_bexp2.to(device)
table_en = YOLO("./table_en.pt")
table_en.to(device)


# ---------------------------
# IMAGE PROCESSING & ORIENTATION CORRECTION
# ---------------------------
def preprocessing(image):
    image = Image.fromarray(np.array(image))
    image = ImageEnhance.Sharpness(image).enhance(3.5)
    image = ImageEnhance.Contrast(image).enhance(1.5)
    image = ImageEnhance.Brightness(image).enhance(0.8)
    return image

def get_rotation_angle(img_shape, box):
    img_h, img_w = img_shape[:2]
    x_min, y_min, x_max, y_max = box
    box_center_x = (x_min + x_max) / 2
    box_center_y = (y_min + y_max) / 2
    if box_center_y < img_h * 0.3:
        return 0
    elif box_center_x > img_w * 0.7:
        return 270
    elif box_center_y > img_h * 0.7:
        return 180
    elif box_center_x < img_w * 0.3:
        return 90
    else:
        return 0

def rotate_image(image, angle):
    (h, w) = image.shape[:2]
    center = (w // 2, h // 2)
    rot_matrix = cv2.getRotationMatrix2D(center, angle, 1.0)
    cos = np.abs(rot_matrix[0, 0])
    sin = np.abs(rot_matrix[0, 1])
    new_w = int((h * sin) + (w * cos))
    new_h = int((h * cos) + (w * sin))
    rot_matrix[0, 2] += (new_w / 2) - center[0]
    rot_matrix[1, 2] += (new_h / 2) - center[1]
    rotated = cv2.warpAffine(image, rot_matrix, (new_w, new_h))
    return rotated

def correct_orientation(image_np):
    results = model_orientation(image_np, conf=0.58, device=device)
    for result in results:
        if len(result.boxes) == 0:
            return image_np
        doc_box = result.boxes.xyxy.cpu().numpy()[0]
        angle = get_rotation_angle(image_np.shape, doc_box)
        return rotate_image(image_np, -angle)
    return image_np

# ---------------------------
# DOCUMENT DETECTION & CROPPING
# ---------------------------
def detect_document(image):
    image_np = np.array(image)
    results = model_classification(image_np, conf=0.50, device=device)
    detected_classes = set()
    labels = []
    bounding_boxes = []
    for result in results:
        for box in result.boxes:
            x1, y1, x2, y2 = map(int, box.xyxy[0])
            conf = box.conf[0]
            cls = int(box.cls[0])
            class_name = model_classification.names[cls]
            detected_classes.add(class_name)
            label = f"{class_name} {conf:.2f}"
            labels.append(label)
            bounding_boxes.append((x1, y1, x2, y2, class_name, conf))
            cv2.rectangle(image_np, (x1, y1), (x2, y2), (0, 255, 0), 2)
            cv2.putText(image_np, label, (x1, y1 - 10),
                        cv2.FONT_HERSHEY_SIMPLEX, 0.5, (0, 255, 0), 2)
    possible = {"front", "bexp1", "bexp2"}
    missing = possible - detected_classes
    if missing:
        labels.append(f"Missing: {', '.join(missing)}")
    return Image.fromarray(image_np), labels, bounding_boxes

def crop_image(image, bounding_boxes):
    cropped = {}
    image_np = np.array(image)
    for (x1, y1, x2, y2, class_name, conf) in bounding_boxes:
        crop = image_np[y1:y2, x1:x2]
        cropped[class_name] = Image.fromarray(crop)
    return cropped

# ---------------------------
# VISION AI API CALL VIA PIXTRAL
# ---------------------------
def vision_ai_api(image, prompt):
    """
    Call the Vision AI API with the provided image and prompt.
    
    Args:
        image: Input image as a PIL Image.
        prompt: Prompt string for the API.
    
    Returns:
        Parsed response from the API.
    """
    # --- 1. Load credentials from env ---
    api_key  = os.getenv("OPENAI_API_KEY", os.getenv("RUNPOD_API_KEY"))
    api_base = os.getenv("OPENAI_API_BASE", os.getenv("RUNPOD_ENDPOINT"))
    if not api_key or not api_base:
        raise ValueError("OPENAI_API_KEY (or RUNPOD_API_KEY) and OPENAI_API_BASE (or RUNPOD_ENDPOINT) must be set")

    # --- 2. Prepare image as Base64 PNG ---
    if not isinstance(image, Image.Image):
        image = Image.fromarray(image).convert("RGB")
    else:
        image = image.convert("RGB")

    buffer = BytesIO()
    image.save(buffer, format="PNG")
    img_b64 = base64.b64encode(buffer.getvalue()).decode("utf-8")
    data_uri = f"data:image/png;base64,{img_b64}"

    # --- 3. Instantiate client & pick model ---
    client = OpenAI(api_key=api_key, base_url=api_base)
    models_list = client.models.list().data
    if not models_list:
        raise RuntimeError("No models available from the endpoint")
    model_id = models_list[0].id

    # --- 4. Build and send the chat‐style request ---
    messages = [
        {
            "role": "user",
            "content": [
                { "type": "text", "text": prompt },
                {
                    "type": "image_url",
                    "image_url": { "url": data_uri }
                },
            ]
        }
    ]
    resp = client.chat.completions.create(
        model=model_id,
        messages=messages,
        temperature=0.8,
        top_p=0.7
    )

    # --- 5. Extract and parse the returned content ---
    response = resp.choices[0].message.content
    
    # DEBUG: Print raw response before parsing
    print("\n" + "="*40 + " RAW API RESPONSE " + "="*40)
    print(response)
    print("="*100 + "\n")
    
    try:
        extracted = extract_json_from_text(response)
        if extracted is not None:
            print(f"✅ Successfully parsed JSON response")
            return extracted
    except json.JSONDecodeError:
        print("❌ Failed to parse JSON, returning raw text")
        return response
    except Exception as e:
        print(f"❌ Unexpected error parsing JSON: {str(e)}")
        return response


# ---------------------------
# HELPER FUNCTIONS
# ---------------------------

def get_best_fuel_match(fuel_value):
    """
    Find the best matching fuel type from the FUEL_TYPES list based on the detected fuel string.
    Returns the most similar match from the FUEL_TYPES list if the match is at least 20%.
    Otherwise, returns the original value.
    """
    if not fuel_value:
        return fuel_value
    
    # Clean and normalize the input
    clean_fuel = fuel_value.strip().upper()
    ft = getfuletype()
    # Special case: if it's already in our list, return it directly
    if clean_fuel in ft:
        return clean_fuel
    
    # Find the best match using sequence matching
    best_match = None
    best_ratio = 0
    
    for fuel in ft:
        # Use SequenceMatcher for better accuracy with OCR errors
        ratio = difflib.SequenceMatcher(None, clean_fuel, fuel).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = fuel
    
    # Only return the best match if it has at least a 20% similarity
    if best_match and best_ratio >= 0.7:  # 20% similarity threshold
        return best_match
    
    # Return the original value if the match is below 20%
    return clean_fuel


def get_best_color_match(detected_color):
    """
    Find the best matching color from the COLORS list based on the detected color string.
    Returns the standardized color name if a good match is found, otherwise returns the original.
    """
    if not detected_color:
        return detected_color
    
    # Clean and normalize the input
    clean_color = detected_color.strip().upper()
    col=getcolors()
    # Special case: if it's already in our list, return it directly
    if clean_color in col:
        return clean_color
    
    # Find the best match using sequence matching
    best_match = None
    best_ratio = 0
    
    for color in col:
        # Use SequenceMatcher for better accuracy with OCR errors
        ratio = difflib.SequenceMatcher(None, clean_color, color).ratio()
        if ratio > best_ratio:
            best_ratio = ratio
            best_match = color
    
    # Only accept matches with good confidence
    if best_match and best_ratio > 0.7:  # 70% similarity threshold
        return best_match
    
    # Return the cleaned original if no good match
    return clean_color


def get_best_match(word, reference_list, threshold=0.7):
    """Return the best match from reference_list based on similarity ratio with word."""
    best_match = difflib.get_close_matches(word, reference_list, n=1, cutoff=threshold)
    return best_match[0] if best_match else None



def clean_tempat_tanggal(temp_tanggal):
    """Clean the 'Tempat - Tanggal' field."""
    # Check if the input string is in the expected format "City Date Month Year"
    parts = temp_tanggal.split()
    
    # If there are not exactly 4 parts, return the original value and show "Invalid Format"
    if len(parts) != 4:
        print(f"Invalid Format: {temp_tanggal}")  # Show the invalid format in the console
        return temp_tanggal  # Return the input as is
    
    city, date, month, year = parts
    
    # Normalize and match the city and month values
    city_lower = city.lower()
    month_lower = month.lower()
    cit=getcities()
    mon=getmonths()

    # Get best match for city and month (same as fuel type logic)
    city_match = get_best_match(city_lower, [city.lower() for city in cit], threshold=0.7)
    if city_match:
        city = city_match

    month_match = get_best_match(month_lower, [m.lower() for m in mon], threshold=0.7)
    if month_match:
        month = month_match

    # Return the cleaned up format
    return f"{city}, {date} {month} {year}"



def clean_document_id(doc_id):
    """Clean 'NO' field: only digits before dot and first character after dot."""
    if not doc_id:
        return doc_id
    ocrm=getocrmapping()
    parts = doc_id.split('.', 1)
    cleaned_digit_part = ''.join(ocrm.get(char, char) for char in parts[0])
    
    if len(parts) > 1:
        suffix = parts[1][0] if parts[1] else ''
        return cleaned_digit_part + '.' + suffix
    else:
        return cleaned_digit_part

def try_parse_json(val):
    """
    Attempt to parse a value as JSON, with fallback methods for extraction.
    
    Args:
        val: Input value to parse.
    
    Returns:
        Parsed JSON object or the original value if parsing fails.
    """
    if isinstance(val, str):
        # First try direct JSON parse
        try:
            return json.loads(val)
        except json.JSONDecodeError:
            pass
        
        # Then try extracting from text
        extracted = extract_json_from_text(val)
        if extracted:
            return extracted
            
        # Finally try key-value pattern matching
        key_value_pattern = r'"([^"]+)"\s*:\s*"([^"]*)"'
        matches = re.findall(key_value_pattern, val)
        if matches:
            return {k.strip(): v.strip() for k, v in matches}
            
    return val

def uppercase_json_values(obj):
    """
    Convert all string values in a JSON object to uppercase.
    """

    if isinstance(obj, dict):
        return {k: uppercase_json_values(v) for k, v in obj.items()}
    elif isinstance(obj, list):
        return [uppercase_json_values(item) for item in obj]
    elif isinstance(obj, str):
        return obj.upper()
    else:
        return obj

def append_to_csv(api_results, img_name, csv_path="output.csv"):
    """
    Append API results to a CSV file.
    
    Args:
        api_results: Dictionary of API results.
        img_name: Name of the image processed.
        csv_path: Path to the CSV file.
    """
    data = {}
    if isinstance(api_results.get("front"), dict):
        data = api_results["front"]
    elif isinstance(api_results.get("bexp1"), dict):
        data = api_results["bexp1"]
    elif isinstance(api_results.get("bexp2"), dict):
        data = api_results["bexp2"]
    row_data = {"Image Name": img_name}
    row_data.update(data)
    fieldnames = ["Image Name"] + list(data.keys())
    file_exists = os.path.exists(csv_path)
    with open(csv_path, "a", newline="", encoding="utf-8") as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fieldnames, quoting=csv.QUOTE_ALL)
        if not file_exists:
            writer.writeheader()
        writer.writerow(row_data)

# ---------------------------
# TABLE POSTPROCESSING FOR TABLE PATCHES
# ---------------------------
def get_table_pattern(patch_image):
    """
    Run the table_en model on the given tight patch image to determine a pattern.
    Returns a boolean list of length 6 where True indicates a non-empty cell.
    """
    img_np = np.array(patch_image)
    results = table_en(img_np, conf=0.63, device=device)
    pattern = [False] * 6

    if results and len(results) > 0 and results[0].boxes is not None and len(results[0].boxes) > 0:
        boxes = results[0].boxes
        rows = []
        for box in boxes:
            xyxy = box.xyxy.cpu().numpy()[0]
            y_min = xyxy[1]
            cls = int(box.cls[0])
            rows.append((y_min, "empty" if cls==0 else "non-empty"))
        rows.sort(key=lambda x: x[0])
        print("Table_en detected rows (y_min, area):", rows)
        for i in range(min(6, len(rows))):
            pattern[i] = True if rows[i][1] == "non-empty" else False
    else:
        print("No table_en detections on patch.")
    print("Final table pattern:", pattern)
    return pattern

def reorder_table_list(ocr_list, pattern):
    """
    Given:
      ocr_list: list of strings from OCR.
      pattern: boolean list of length 6 indicating which rows should be non-empty.
    Returns a list of 6 strings with assigned values.
    """
    def is_empty(val):
        return str(val).strip().lower() in {"empty", "null", ""}
    non_empty = [v for v in ocr_list if not is_empty(v)]
    print("Original OCR non-empty values:", non_empty)
    new_values = []
    for flag in pattern:
        if flag:
            if non_empty:
                new_val = non_empty.pop(0)
                new_values.append(new_val)
            else:
                new_values.append("empty")
        else:
            new_values.append("empty")
    print("Reordered table list:", new_values)
    return new_values

# ---------------------------
# POST-PROCESSING FUNCTION
# ---------------------------
def extract_json_from_text(text):
    """
    Extract JSON content from markdown-style code blocks in text.
    """

    json_pattern = r'```json(.*?)```'
    matches = re.findall(json_pattern, text, re.DOTALL)
    if matches:
        json_str = matches[0].strip()
        try:
            return json.loads(json_str)
        except Exception:
            pass
    return None

def process_model_value(value):
    mapping = {
        '0': 'O', '1': 'I', '2': 'Z', '3': 'E', '4': 'A', '5': 'S', '6': 'G', '7': 'T', '8': 'B', '9': 'P'
    }
    
    def replacer(match):
        digit = match.group(0)
        return mapping.get(digit, '')
    
    return re.sub(r'\d', replacer, value)

def post_process_json(json_data):
    # Mapping for key renaming.
    mapping_keys = {
        "POKOK 1": "PKOK BBNKB",
        "POKOK 2": "POKOK PKB",
        "POKOK 3": "POKOK SWDKLJJ",
        "POKOK 4": "POKOK PENERBITAN STNK",
        "POKOK 5": "POKOK PENERBITAN TNKB/NRKB PILIHAN",
        "POKOK 6": "POKOK JUMLAH",
        "SANSKI ADM 1": "SANSKI ADM BBNKB",
        "SANSKI ADM 2": "SANSKI ADM PKB",
        "SANSKI ADM 3": "SANSKI ADM SWDKLJJ",
        "SANSKI ADM 4": "SANSKI ADM PENERBITAN STNK",
        "SANSKI ADM 5": "SANSKI ADM PENERBITAN TNKB/NRKB PILIHAN",
        "SANSKI ADM 6": "SANSKI ADM JUMLAH",
        "JUMLAH 1": "JUMLAH BBNKB",
        "JUMLAH 2": "JUMLAH PKB",
        "JUMLAH 3": "JUMLAH SWDKLJJ",
        "JUMLAH 4": "JUMLAH PENERBITAN STNK",
        "JUMLAH 5": "JUMLAH PENERBITAN TNKB/NRKB PILIHAN",
        "JUMLAH 6": "JUMLAH JUMLAH"
    }
    
    keys_for_value_formatting = set(mapping_keys.values())
    
    if isinstance(json_data, dict):
        new_data = {}
        for key, value in json_data.items():
            processed_value = post_process_json(value)
            new_key = mapping_keys.get(key, key)
            
            if new_key == "Title" and isinstance(processed_value, str):
                processed_value = re.sub(r'\d+', '', processed_value.upper())
            
            if new_key == "MODEL" and isinstance(processed_value, str):
                processed_value = process_model_value(processed_value)
            
            if new_key == "NO" and isinstance(processed_value, str):
                processed_value = processed_value.replace(" ", "")
            
            if new_key in keys_for_value_formatting and isinstance(processed_value, str):
                processed_value = processed_value.replace(',', '.').replace(' ', '')
                # Remove alphabets except x/X.
                no_alpha = re.sub(r'[A-WYZa-wyz]', '', processed_value)
                if no_alpha == '':
                    processed_value = "EMPTY"
                else:
                    processed_value = no_alpha
            
            new_data[new_key] = processed_value
        return new_data
    elif isinstance(json_data, list):
        return [post_process_json(item) for item in json_data]
    else:
        return json_data

# ---------------------------
# ORDERING FINAL JSON KEYS
# ---------------------------
front_order = [
    "Title","Tempat - Tanggal","NO","NOMOR REGISTRASI","NAMA PEMILIK","ALAMAT",
    "MERK","TYPE","JENIS","MODEL","TAHUN PEMBUATAN","ISI SILINDER / DAYA LISTRIK",
    "NOMOR RANGKA","NOMOR MESIN","NIK/TDP/NIB/KITAS/KITAP","WARNA","BAHAN BAKAR",
    "WARNA TNKB","TAHUN REGISTRASI","NOMOR BPKB","KODE LOKASI","NO URUT PENDAFTARAN",
    "BERLAKU SAMPAI","QR CODE"
]

bexp1_order = [
    "Title","NOMOR REGISTRASI","NAMA PEMILIK","ALAMAT","MERK/TYPE","JENIS/MODEL",
    "TAHUN PEMBUATAN/PERAKITAN","WARNA KB","ISI SILINDER/HP","NOMOR RANGKA/NIK",
    "NOMOR MESIN","NO BPKB","BERLAKU S/D","BAHAN BAKAR","WARNA TNKB",
    "KEPEMILIKAN KE","NO REGISTRASI LAMA","TAHUN REGISTRASI","KODE NJKB","NO",
    "ASAL DAERAH","NO. URUT","NO. KOHIR","NIK/NO.HP","DITETAPKAN TANGGAL",
    "PENETAPAN","KASIR","PKOK BBNKB","POKOK PKB","POKOK SWDKLJJ",
    "POKOK PENERBITAN STNK","POKOK PENERBITAN TNKB/NRKB PILIHAN","POKOK JUMLAH",
    "SANSKI ADM BBNKB","SANSKI ADM PKB","SANSKI ADM SWDKLJJ",
    "SANSKI ADM PENERBITAN STNK","SANSKI ADM PENERBITAN TNKB/NRKB PILIHAN",
    "SANSKI ADM JUMLAH","JUMLAH BBNKB","JUMLAH PKB","JUMLAH SWDKLJJ",
    "JUMLAH PENERBITAN STNK","JUMLAH PENERBITAN TNKB/NRKB PILIHAN","JUMLAH JUMLAH"
]

bexp2_order = [
    "Title","NOMOR REGISTRASI","NAMA PEMILIK","ALAMAT","MERK","TYPE","JENIS",
    "MODEL","TAHUN PEMBUATAN","WARNA","NOMOR RANGKA/NIK/VIN","NOMOR MESIN",
    "ISI SILINDER/HP","BAHAN BAKAR","WARNA TNKB","TAHUN REGISTRASI","NOMOR BPKB",
    "IDENT","BERLAKU SAMPAI","NO","ASAL DAERAH","NO. URUT","NO. KOHIR","NIK",
    "PKOK BBNKB","POKOK PKB","POKOK SWDKLJJ","POKOK PENERBITAN STNK",
    "POKOK PENERBITAN TNKB/NRKB PILIHAN","POKOK JUMLAH","SANSKI ADM BBNKB",
    "SANSKI ADM PKB","SANSKI ADM SWDKLJJ","SANSKI ADM PENERBITAN STNK",
    "SANSKI ADM PENERBITAN TNKB/NRKB PILIHAN","SANSKI ADM JUMLAH","JUMLAH BBNKB",
    "JUMLAH PKB","JUMLAH SWDKLJJ","JUMLAH PENERBITAN STNK",
    "JUMLAH PENERBITAN TNKB/NRKB PILIHAN","JUMLAH JUMLAH"
]

def order_final_json(result, order_list):
    """
    Given a result dictionary and an order list, returns an OrderedDict
    with keys in the specified order. Missing keys are set to "EMPTY".
    """
    ordered = OrderedDict()
    for key in order_list:
        ordered[key] = result.get(key, "EMPTY")
    return ordered

# ---------------------------
# PREDICTION PIPELINE
# ---------------------------
def predict(image):
    """
    Pipeline: Preprocess → Detect → Crop → Correct Orientation → Patch Detection & OCR.
    OCR responses from patches are merged into one JSON output.
    """
    try: 
        img_name = "unknown_image"
        if isinstance(image, str):
            img_name = os.path.basename(image)
        elif hasattr(image, "name"):
            img_name = os.path.basename(image.name)
        
        processed_image = preprocessing(image)  # Enhance image
        detected_image, labels, bounding_boxes = detect_document(processed_image)
        cropped_images = crop_image(processed_image, bounding_boxes)
        
        corrected_images = {}
        for cls, img in cropped_images.items():
            corrected_np = correct_orientation(np.array(img))
            corrected_images[cls] = Image.fromarray(corrected_np)
        
        doc_type = None
        for dt in ["front", "bexp1", "bexp2"]:
            if dt in corrected_images:
                doc_type = dt
                break
        if doc_type is None:
            return detected_image, labels, "No document type detected."
        
        main_image = corrected_images[doc_type]
        
        # Select patch model based on document type
        if doc_type == "front":
            patch_model = model_patch_front
            prompts_file = "front_prompts.py"
        elif doc_type == "bexp1":
            patch_model = model_patch_bexp1
            prompts_file = "bexp1_prompts.py"
        elif doc_type == "bexp2":
            patch_model = model_patch_bexp2
            prompts_file = "bexp2_prompts.py"
        
        patch_results = patch_model(np.array(main_image), conf=0.43, device=device)
        temp_dir = tempfile.mkdtemp()
        
        patch_ocr_results = {}
        table_patch_images = {}  # Store tight crops for table patches
        prompts = load_prompts(prompts_file)
        
        for result in patch_results:
            for box in result.boxes:
                x1, y1, x2, y2 = map(int, box.xyxy[0])
                patch_name = patch_model.names[int(box.cls[0])]
                patch_crop = main_image.crop((x1, y1, x2, y2))
                patch_file_path = os.path.join(temp_dir, f"{patch_name}_{x1}_{y1}.jpg")
                patch_crop.save(patch_file_path)
                if patch_name in {"b2-pokok", "b2-sanksi", "b2-jumlah", "b1-pokok", "b1-sanksi", "b1-jumlah"}:
                    table_patch_images[patch_name] = patch_crop.copy()
                prompt_key = patch_name.replace("-", "_")
                patch_prompt = prompts.get(prompt_key, "Please provide document details.")
                patch_response = vision_ai_api(patch_crop.convert("L"), patch_prompt)
                patch_ocr_results[patch_name] = try_parse_json(patch_response)
        
        shutil.rmtree(temp_dir)
        
        merged_result = {}
        for patch, result in patch_ocr_results.items():
            if isinstance(result, dict):
                merged_result.update(result)
        
        # Mapping logic for specific patch keys
        if doc_type in ["bexp1", "bexp2"]:
            mapping = {
                "b2-pokok": "POKOK",
                "b2-sanksi": "SANSKI ADM",
                "b2-jumlah": "JUMLAH",
                "b1-pokok": "POKOK",
                "b1-sanksi": "SANSKI ADM",
                "b1-jumlah": "JUMLAH"
            }
            
            # Apply mapping for patches
            for patch_key, group in mapping.items():
                if patch_key in patch_ocr_results:
                    ocr_dict = patch_ocr_results[patch_key]
                    ocr_list = ocr_dict.get("table_values", [])
                    if patch_key in table_patch_images:
                        table_crop = table_patch_images[patch_key]
                        pattern = get_table_pattern(table_crop)
                    else:
                        pattern = [False, True, False, True, True, False]
                    new_order = reorder_table_list(ocr_list, pattern)
                    for i, val in enumerate(new_order, start=1):
                        clean_val = val.replace("VALUE: ", "")
                        merged_result[f"{group} {i}"] = clean_val

        if "table_values" in merged_result:
            del merged_result["table_values"]
        
        # Handle 'Tempat - Tanggal' field if available
        if "Tempat - Tanggal" in merged_result:
            merged_result["Tempat - Tanggal"] = clean_tempat_tanggal(merged_result["Tempat - Tanggal"])
        
        # Handle 'NO' field (Clean the "NO" field)
        if "NO" in merged_result:
            merged_result["NO"] = clean_document_id(merged_result["NO"])

        if "WARNA" in merged_result:
            merged_result["WARNA"] = get_best_color_match(merged_result["WARNA"])

        if "WARNA TNKB" in merged_result:
            merged_result["WARNA TNKB"] = get_best_color_match(merged_result["WARNA TNKB"])

        if "BAHAN BAKAR" in merged_result:
            merged_result["BAHAN BAKAR"] = get_best_fuel_match(merged_result["BAHAN BAKAR"])
        
        # Final JSON response with merged OCR results
        final_response = {
            "front": merged_result if doc_type == "front" else None,
            "bexp1": merged_result if doc_type == "bexp1" else None,
            "bexp2": merged_result if doc_type == "bexp2" else None
        }
        
        final_response_upper = uppercase_json_values(final_response)
        final_response_post = post_process_json(final_response_upper)
        
        # Order the final JSON keys according to the document type
        if doc_type == "front":
            ordered_result = order_final_json(final_response_post["front"], front_order)
            final_response_post["front"] = ordered_result
        elif doc_type == "bexp1":
            ordered_result = order_final_json(final_response_post["bexp1"], bexp1_order)
            final_response_post["bexp1"] = ordered_result
        elif doc_type == "bexp2":
            ordered_result = order_final_json(final_response_post["bexp2"], bexp2_order)
            final_response_post["bexp2"] = ordered_result

        pretty_api_results = json.dumps(final_response_post, indent=2, ensure_ascii=False)
        return main_image, labels, pretty_api_results, final_response_post
    except Exception:
        tb = traceback.format_exc()
        # return placeholder image + stack-trace
        placeholder = Image.new("RGB", (512,512), color=(240,240,240))
        return placeholder, [], f"❌ Error during processing:\n{tb}", {}