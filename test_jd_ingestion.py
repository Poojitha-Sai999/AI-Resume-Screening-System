import cv2
import pytesseract
import numpy as np
import re

# ---------------- IMAGE PREPROCESS ---------------- #

def preprocess_image(path):

    img = cv2.imread(path)

    # resize (very important for posters)
    img = cv2.resize(img, None, fx=2, fy=2, interpolation=cv2.INTER_CUBIC)

    gray = cv2.cvtColor(img, cv2.COLOR_BGR2GRAY)

    # remove background colors
    blur = cv2.GaussianBlur(gray, (5,5), 0)

    # adaptive threshold (BEST for posters)
    thresh = cv2.adaptiveThreshold(
        blur, 255,
        cv2.ADAPTIVE_THRESH_GAUSSIAN_C,
        cv2.THRESH_BINARY,
        31, 2
    )

    # remove noise dots
    kernel = np.ones((2,2), np.uint8)
    clean = cv2.morphologyEx(thresh, cv2.MORPH_OPEN, kernel)

    return clean


# ---------------- OCR ---------------- #

def extract_text_ocr(path):

    img = preprocess_image(path)

    config = r'--oem 3 --psm 6'
    text = pytesseract.image_to_string(img, config=config)

    return text


# ---------------- TEXT CLEANING ---------------- #

def clean_ocr_text(text):

    # remove weird characters
    text = re.sub(r'[^a-zA-Z0-9\s:/().,+-]', ' ', text)

    # fix common OCR mistakes
    fixes = {
        "Flpkart": "Flipkart",
        "Oata": "Data",
        "Wansactions": "Transactions",
        "SOK": "SDK",
        "Juspoy": "Juspay",
        "Al": "AI",
        "fs": "is",
        "l": "1"
    }

    for k,v in fixes.items():
        text = text.replace(k, v)

    # remove multiple spaces
    text = re.sub(r'\s+', ' ', text)

    return text.strip()


# ---------------- MAIN FUNCTION ---------------- #

def process_jd_image(path):

    raw = extract_text_ocr(path)
    cleaned = clean_ocr_text(raw)

    return cleaned