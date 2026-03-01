import re
from difflib import get_close_matches

# Known technical vocabulary (acts like a dictionary)
TECH_WORDS = [
    "python","java","c++","javascript","nodejs","react","mongodb","sql","git",
    "rest","api","restapi","rest api","docker","kubernetes","cloud","aws","gcp","azure",
    "machine","learning","deep","learning","ai","nlp","pytorch","tensorflow","pandas","numpy",
    "scikit","sklearn","data","analysis","backend","frontend","database","system","design"
]


def correct_word(word: str) -> str:
    """Fix OCR spelling mistakes using fuzzy matching"""

    word_clean = re.sub(r'[^a-zA-Z0-9]', '', word.lower())

    if len(word_clean) < 3:
        return word

    matches = get_close_matches(word_clean, TECH_WORDS, n=1, cutoff=0.75)

    if matches:
        return matches[0]

    return word


def normalize_ocr_text(text: str) -> str:
    """Fix noisy OCR text"""

    words = text.split()
    corrected_words = [correct_word(w) for w in words]

    return " ".join(corrected_words)
