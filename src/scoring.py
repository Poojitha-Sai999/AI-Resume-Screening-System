from src.vectorizer import vectorize_texts, compute_similarity
from src.semantic_matcher import semantic_similarity

SECTION_WEIGHTS = {
    "skills": 0.4,
    "experience": 0.3,
    "projects": 0.2,
    "education": 0.1,
}


def score_sections_tfidf(jd_text: str, sections: dict):
    scores = {}

    for section, text in sections.items():
        if not text.strip():
            scores[section] = 0
            continue

        texts = [jd_text, text]
        _, matrix = vectorize_texts(texts)

        score = compute_similarity(matrix[0], matrix[1])

        scores[section] = score * 100   # ⭐ FIX

    return scores


def score_sections_sbert(jd_text: str, sections: dict):
    scores = {}

    for section, text in sections.items():
        if not text.strip():
            scores[section] = 0
            continue

        score = semantic_similarity(jd_text, text)

        scores[section] = score * 100   # ⭐ FIX

    return scores
