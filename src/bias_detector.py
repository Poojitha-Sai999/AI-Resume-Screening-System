import re


# words that may introduce hiring bias
BIAS_TERMS = [
    "young", "old", "age", "male", "female", "married",
    "single", "religion", "caste", "hindu", "muslim",
    "christian", "boy", "girl", "man", "woman",
    "native", "mother tongue", "english speaking only",
    "north indian", "south indian"
]


def detect_bias(text: str) -> dict:
    """
    Detect potentially biased words in job description
    """
    text_lower = text.lower()

    found = []
    for word in BIAS_TERMS:
        if word in text_lower:
            found.append(word)

    return {
        "biased": len(found) > 0,
        "bias_terms": found
    }


def mask_sensitive_info(text: str) -> str:
    """
    Remove personal identifiable information from resume
    (for fairness during screening)
    """

    # emails
    text = re.sub(r'\S+@\S+', '[EMAIL]', text)

    # phone numbers
    text = re.sub(r'\b\d{10}\b', '[PHONE]', text)

    # gender words
    text = re.sub(r'\b(he|she|him|her|male|female)\b', '[GENDER]', text, flags=re.I)

    # age mentions
    text = re.sub(r'\b\d{2}\s*(years|yrs)\s*old\b', '[AGE]', text, flags=re.I)

    # names (very simple assumption: capitalized words)
    text = re.sub(r'\b[A-Z][a-z]{2,}\b', '[NAME]', text)

    return text
