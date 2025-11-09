import runpod
import time  
import base64
from io import BytesIO
from PIL import Image
import json
from main import predict

def handler(event):
    """
    This function processes incoming requests to your Serverless endpoint.
    
    Args:
        event (dict): Contains the input data and request metadata
        
    Returns:
        Any: The result to be returned to the client
    """
    print(f"Worker Start")
    
    try:
        # Extract input data
        input = event['input']
        # prompt = input.get('prompt')  
        image_data = input.get('image')
        
        # Process image if provided
        if image_data:
            print("Processing image...")
            # Extract base64 string (remove data URI prefix if present)
            if 'base64,' in image_data:
                image_data = image_data.split('base64,')[1]
            
            # Decode base64 to image
            image_bytes = base64.b64decode(image_data)
            image = Image.open(BytesIO(image_bytes))
            
            # Call predict function with image and prompt
            _, _, _, result = predict(image)
            return result
        else:
            print("No image provided, returning prompt only")
            return {"error": "No image provided"}
            
    except Exception as e:
        print(f"Error in handler: {str(e)}")
        return {"error": str(e)}

# Start the Serverless function when the script is run
if __name__ == '__main__':
    runpod.serverless.start({'handler': handler})
