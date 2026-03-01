from src.parser import extract_text
from src.preprocess import preprocess_text
from src.vectorizer import vectorize_texts, compute_similarity

resume_path = "data/resumes/sample_resume.pdf"

jd_text = """
Looking for an AI/ML engineering student skilled in Python, machine learning,
NLP, data preprocessing, SQL, and Git. Experience with internships and projects
in analytics or AI is preferred.
"""

resume_raw = extract_text(resume_path)
resume_clean = preprocess_text(resume_raw)
jd_clean = preprocess_text(jd_text)

texts = [jd_clean, resume_clean]

vectorizer, matrix = vectorize_texts(texts)

score = compute_similarity(matrix[0], matrix[1])

print("Match Score:", round(score * 100, 2), "%")
