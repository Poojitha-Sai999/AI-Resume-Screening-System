from src.parser import extract_text
from src.preprocess import preprocess_text
from src.vectorizer import vectorize_texts
from src.explain import top_tfidf_terms


resume_path = "data/resumes/high_match_resume.pdf"

jd_text = """
Looking for an AI/ML engineering student skilled in Python, machine learning,
NLP, SQL, Git, PyTorch, and cloud tools.
"""

resume_raw = extract_text(resume_path)
resume_clean = preprocess_text(resume_raw)
jd_clean = preprocess_text(jd_text)

vectorizer, matrix = vectorize_texts([jd_clean, resume_clean])

terms = top_tfidf_terms(vectorizer, matrix[0], matrix[1])

print("\n🔍 TOP MATCHING TERMS:\n", terms)
