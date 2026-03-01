from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.metrics.pairwise import cosine_similarity


def vectorize_texts(texts):
    """
    Convert texts into TF-IDF vectors
    """
    vectorizer = TfidfVectorizer(stop_words="english")
    matrix = vectorizer.fit_transform(texts)
    return vectorizer, matrix


def compute_similarity(vec1, vec2):
    """
    Returns cosine similarity BETWEEN 0 AND 1
    """
    sim = cosine_similarity(vec1, vec2)[0][0]

    # Safety clamp
    if sim < 0:
        sim = 0
    if sim > 1:
        sim = 1

    return float(sim)
