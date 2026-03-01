import re
from sklearn.feature_extraction.text import TfidfVectorizer


def clean_tokens(tokens):
    cleaned = []
    for t in tokens:
        t = t.lower().strip()

        # Remove short tokens
        if len(t) < 4:
            continue

        # Remove numeric-heavy tokens
        if re.search(r'\d', t):
            continue

        # Remove non-alphabetic tokens
        if not re.match(r'^[a-zA-Z\s]+$', t):
            continue

        cleaned.append(t)

    return cleaned


def explain_match(jd_text, resume_text, section_scores=None, semantic_score=None):

    vectorizer = TfidfVectorizer(stop_words="english", max_features=100)

    tfidf = vectorizer.fit_transform([jd_text, resume_text])

    feature_names = vectorizer.get_feature_names_out()

    jd_vector = tfidf.toarray()[0]
    resume_vector = tfidf.toarray()[1]

    matched = []
    missing = []

    for i, word in enumerate(feature_names):
        if jd_vector[i] > 0 and resume_vector[i] > 0:
            matched.append(word)
        elif jd_vector[i] > 0 and resume_vector[i] == 0:
            missing.append(word)

    matched = clean_tokens(matched)[:15]
    missing = clean_tokens(missing)[:15]

    return {
        "matched_skills": matched,
        "missing_skills": missing,
        "match_percentage": round((len(matched)/(len(matched)+len(missing)+1))*100,2),
        "section_scores": section_scores,
        "semantic_score": semantic_score
    }