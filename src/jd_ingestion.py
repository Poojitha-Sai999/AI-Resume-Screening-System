import cv2
import pytesseract
import numpy as np


def process_jd_image(image_path: str) -> str:
    """
    Advanced OCR pipeline for better text extraction
    """

    # Read image
    img = cv2.imread(image_path)

    if img is None:
        return ""

    # Convert to grayscale
    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # Upscale image (important for small fonts)
    gray = cv2.resize(gray, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    # Denoise
    gray = cv2.medianBlur(gray, 3)

    # Increase contrast using CLAHE
    clahe = cv2.createCLAHE(clipLimit=3.0, tileGridSize=(8,8))
    gray = clahe.apply(gray)

    # Threshold
    _, thresh = cv2.threshold(gray, 0, 255, cv2.THRESH_BINARY + cv2.THRESH_OTSU)

    # OCR config
    custom_config = r'--oem 3 --psm 6 -l eng'

    text = pytesseract.image_to_string(thresh, config=custom_config)

    # Clean obvious garbage tokens
    cleaned_lines = []
    for line in text.split("\n"):
        line = line.strip()
        if len(line) > 3:
            cleaned_lines.append(line)

    return "\n".join(cleaned_lines)