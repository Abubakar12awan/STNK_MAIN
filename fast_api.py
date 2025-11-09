from fastapi import FastAPI, File, UploadFile
from fastapi.responses import ORJSONResponse
from fastapi.middleware.cors import CORSMiddleware
from PIL import Image
import io
import json

from main import predict  # Import your custom prediction function

# Initialize FastAPI app with ORJSON for faster and compact JSON responses
app = FastAPI(default_response_class=ORJSONResponse)

# Enable CORS (Cross-Origin Resource Sharing) for all domains and methods
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],  # Allow requests from any origin
    allow_methods=["*"],  # Allow all HTTP methods
    allow_headers=["*"],  # Allow all headers
)

# Define prediction endpoint to handle image upload and return prediction results
@app.post("/predict")
async def predict_endpoint(file: UploadFile = File(...)):
    # Read uploaded file as bytes
    image_bytes = await file.read()

    # Load image using PIL and ensure it's in RGB mode
    image = Image.open(io.BytesIO(image_bytes)).convert("RGB")

    # Call the predict function with the image
    output_image, output_text, pretty_output_json, output_json = predict(image)

    # Return text and raw JSON output
    return {
        "text": output_text,
        "json_output": output_json
    }

# Run the FastAPI app using Uvicorn if the file is executed directly
if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="0.0.0.0", port=8080)
