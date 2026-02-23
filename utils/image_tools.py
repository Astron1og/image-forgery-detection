import cv2
import numpy as np
from PIL import Image
import io

def error_level_analysis(image_bytes, quality=90):
    # Convert bytes to a PIL Image
    original_image = Image.open(io.BytesIO(image_bytes)).convert('RGB')
    
    # Temporarily save image at a lower quality
    temp_buffer = io.BytesIO()
    original_image.save(temp_buffer, format='JPEG', quality=quality)
    temp_buffer.seek(0)
    
    # Re-open the lower quality image
    resaved_image = Image.open(temp_buffer)
    
    # Calculate the absolute difference between original and resaved
    # Tampered areas usually have different error levels than the rest of the image
    original_np = np.array(original_image).astype(np.float32)
    resaved_np = np.array(resaved_image).astype(np.float32)
    
    diff = np.abs(original_np - resaved_np)
    
    # Scale the difference so it's visible (boost the brightness of errors)
    scale = 255.0 / (np.max(diff) if np.max(diff) > 0 else 1)
    ela_result = (diff * scale).astype(np.uint8)
    
    return original_np.astype(np.uint8), ela_result