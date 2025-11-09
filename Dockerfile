# Use an official lightweight Python runtime as a base image.
FROM python:3.10-slim

# Upgrade pip
RUN pip install --upgrade pip

# Set environment variables (can be overridden at runtime)
ENV RUNPOD_API_KEY=""
ENV RUNPOD_ENDPOINT=""

# Set the working directory
WORKDIR /app

RUN apt-get update && apt-get install -y --no-install-recommends \
    libgl1 \
    libglib2.0-0 \
    libsm6 \
    libxext6 \
    libxrender-dev \
    && rm -rf /var/lib/apt/lists/*
    
# Copy requirements first for better caching
COPY requirements.txt ./
RUN pip install --no-cache-dir -r requirements.txt

# Copy the rest of the application
COPY . .

# Install additional packages if needed
RUN pip install --no-cache-dir runpod pillow requests

# Run the application
CMD ["python3", "-u", "rp_handler.py"]  # Or your main script name