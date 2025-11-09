# STNK OCR Vehicle License 🚗

An OCR (Optical Character Recognition) system designed to process and extract information from Indonesian vehicle licenses (STNK - Surat Tanda Nomor Kendaraan).

## 📁 Project Structure

```
STNK_OCR/
├── bexp1_prompts.py
├── bexp2_prompts.py
├── Dockerfile
├── examples/
│   ├── image_45.jpg
│   ├── image_541.jpg
│   └── Image_8919.jpg
├── fast_api.py
├── front_prompts.py
├── gradio_app.py
├── main.py
├── model_files/
│   ├── doc_classify.pt
│   ├── orientation_correction.pt
│   ├── patch_bexp1.pt
│   ├── patch_bexp2.pt
│   ├── patch_front.pt
│   └── table_en.pt
├── models.py
├── requirements.txt
├── rp_handler.py
├── services.py
└── test_input.json
```

## 🚀 Quick Start

### Prerequisites

- Python 3.x
- Required Python packages (listed in `requirements.txt`)
- GPU support (recommended)

### Installation

1. Clone the repository:
```bash
git clone <repository-url>
cd STNK_OCR
```

2. Install dependencies:
```bash
pip install -r requirements.txt
```

3. Place model files in the correct location:
   - Ensure all `.pt` model files are placed in the `model_files/` directory
   - Required models:
     - doc_classify.pt
     - orientation_correction.pt
     - patch_bexp1.pt
     - patch_bexp2.pt
     - patch_front.pt
     - table_en.pt

### 🏃‍♂️ Running the Application

The application consists of three services that run simultaneously using `services.py`:

1. InternVL2 OCR Service (Port: 23333)
2. Pixtral API Service (Port: 3203)
3. Gradio Web Interface (Port: 7860)

To start all services:
```bash
python services.py
```

The script will:
1. Initialize InternVL2 OCR service
2. Start the Pixtral API server
3. Launch the Gradio web interface
4. Monitor and maintain all services

## 🎯 Features

- Document Classification
- Orientation Correction
- Text Extraction from STNK
- Multiple Processing Regions Support
- Web Interface for Easy Usage
- API Endpoints for Integration

## 📂 Component Description

- `services.py`: Main orchestrator for all services
- `gradio_app.py`: Web interface implementation
- `fast_api.py`: API endpoints implementation
- `models.py`: Core model implementations
- `*_prompts.py`: Prompt templates for different sections
- `rp_handler.py`: Request/Response handler

## 🔧 Configuration

The services run on the following default ports:
- InternVL2 OCR: `23333`
- Pixtral API: `3203`
- Gradio Interface: `7860`

## 🐳 Docker Support

A Dockerfile is provided for containerized deployment:
Use this Docker to build a container and use it for deployment. Refer to the documentations:
1) Runpod Serverless deployment: https://docs.google.com/document/d/1EIVYIeeAHEidZ8xT9umJ5-MUIQU-LkPHT8BpWLuvVzM/edit?usp=sharing
2) Local Deployment: https://docs.google.com/document/d/1OI785s8zYY-Rb58xtNfr_NwCj3g0AGWLjKX_rAfiW8k/edit?usp=sharing
3) Gradio with serverless: https://docs.google.com/document/d/1nx_vxY3sajlsNiTdNz2rIIc0U_iqMA6Z/edit?usp=sharing&ouid=115206249410676341009&rtpof=true&sd=true
