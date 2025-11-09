import os
import subprocess
import socket
import time

def is_port_open(port, host='0.0.0.0'):
    with socket.socket(socket.AF_INET, socket.SOCK_STREAM) as s:
        return s.connect_ex((host, port)) == 0

def wait_for_port(port, host='0.0.0.0'):
    print(f"Waiting for port {port} to be live...")
    while not is_port_open(port, host):
        time.sleep(1)
    print(f"Service is live on port {port}")

def run_command(command):
    print(f"Running: {command}")
    process = subprocess.Popen(command, shell=True)
    return process

def main():
    # Set environment variables
    os.environ['HF_HOME'] = '/workspace/.cache'
    print("Environment variables set.")

    # Run lmdeploy serve and wait
    lmdeploy_command = "lmdeploy serve api_server OpenGVLab/InternVL2_5-8B --server-port 23333 --tp 1"
    lmdeploy_process = run_command(lmdeploy_command)
    wait_for_port(23333)

    # Run uvicorn and wait
    uvicorn_command = "uvicorn pixtral_n:app --port 3203 --host 0.0.0.0"
    uvicorn_process = run_command(uvicorn_command)
    wait_for_port(3203)

    # Run Gradio app and wait
    gradio_command = "python gradio_app.py"
    gradio_process = run_command(gradio_command)
    wait_for_port(7860)

    # Keep processes alive
    lmdeploy_process.wait()
    uvicorn_process.wait()
    gradio_process.wait()

if __name__ == "__main__":
    main()