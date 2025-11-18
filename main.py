# -----------------------------
# NRIC Clipboard Masking Tool
# -----------------------------
import cv2
import pytesseract
import re
from PIL import Image, ImageGrab
import numpy as np
import io
import win32clipboard
import time
import hashlib

# -----------------------------
# Tesseract executable path
# -----------------------------
pytesseract.pytesseract.tesseract_cmd = r"C:\Program Files\Tesseract-OCR\tesseract.exe"

# -----------------------------
# NRIC regex (Singapore example)
# -----------------------------
nric_pattern = re.compile(r'^[=:$\s]*[1$S5MTFG]\d{7}[!210A-Z]$', re.IGNORECASE)

# -----------------------------
# Masking function
# -----------------------------
def mask_image(pil_img, upscale=3.0, use_blur=False):
    """
    Mask NRICs (or any sensitive info) in a PIL.Image using pytesseract OCR.
    
    Inputs:
        pil_img : PIL.Image
        upscale : float, optional. Scale image for better OCR detection.
        use_blur : bool, optional. If True, blur sensitive info; else black rectangle.
        
    Returns:
        PIL.Image with masked sensitive information
    """
    # Convert PIL → OpenCV BGR
    image = cv2.cvtColor(np.array(pil_img), cv2.COLOR_RGB2BGR)
    
    # Optional upscale to improve OCR detection
    if upscale != 1.0:
        height, width = image.shape[:2]
        image = cv2.resize(image, (int(width * upscale), int(height * upscale)), interpolation=cv2.INTER_CUBIC)
    
    # Convert to RGB for pytesseract
    rgb_image = cv2.cvtColor(image, cv2.COLOR_BGR2RGB)
    
    # OCR detection
    ocr_data = pytesseract.image_to_data(
        rgb_image,
        output_type=pytesseract.Output.DICT,
        config="--oem 1 --psm 6"
    )
    
    # Iterate and mask NRICs
    for i, text in enumerate(ocr_data['text']):
        if re.fullmatch(nric_pattern, text.strip()):
            x, y, w, h = ocr_data['left'][i], ocr_data['top'][i], ocr_data['width'][i], ocr_data['height'][i]
            
            if use_blur:
                roi = image[y:y+h, x:x+w]
                roi = cv2.GaussianBlur(roi, (51, 51), 0)
                image[y:y+h, x:x+w] = roi
            else:
                cv2.rectangle(image, (x, y), (x + w, y + h), (0, 0, 0), -1)
    
    # Convert back to PIL
    masked_pil = Image.fromarray(cv2.cvtColor(image, cv2.COLOR_BGR2RGB))
    return masked_pil

# -----------------------------
# Put PIL.Image into Windows clipboard
# -----------------------------
def set_clipboard_image(pil_img):
    """Put PIL.Image into Windows clipboard"""
    output = io.BytesIO()
    pil_img.convert("RGB").save(output, "BMP")
    data = output.getvalue()[14:]  # BMP header fix
    output.close()

    win32clipboard.OpenClipboard()
    win32clipboard.EmptyClipboard()
    win32clipboard.SetClipboardData(win32clipboard.CF_DIB, data)
    win32clipboard.CloseClipboard()

def image_hash(img):
    """Return an MD5 hash for a PIL image"""
    return hashlib.md5(img.tobytes()).hexdigest()

# -----------------------------
# Helper to get image from clipboard
# -----------------------------
def get_clipboard_image():
    img = ImageGrab.grabclipboard()
    if isinstance(img, Image.Image):
        return img
    return None

# -----------------------------
# Continuous clipboard watcher
# -----------------------------
def clipboard_watcher():
    print("📋 NRIC Clipboard Masking Tool Started")
    print("=" * 50)
    print("Copy an image with NRIC to automatically mask it.")
    print("Press Ctrl+C to exit.\n")
    
    last_hash = None
    
    try:
        while True:
            img = get_clipboard_image()
            
            if img is not None:
                # Use MD5 hash to avoid reprocessing same clipboard image
                img_hash = image_hash(img)
                
                if img_hash != last_hash:
                    print("🔍 Image detected in clipboard… masking it.")
                    
                    masked = mask_image(img)  # use your existing mask_image function
                    set_clipboard_image(masked)  # puts masked image back in clipboard
                    
                    print("✅ Masked image placed back in clipboard.")
                    
                    # Update last_hash to the masked image hash
                    last_hash = image_hash(masked)
            
            time.sleep(0.5)
    
    except KeyboardInterrupt:
        print("\n\n👋 Exiting NRIC Masking Tool. Goodbye!")

# -----------------------------
# Main entry point
# -----------------------------
if __name__ == "__main__":
    clipboard_watcher()
