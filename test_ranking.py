from pathlib import Path

from src.parser import extract_text
from src.preprocess import preprocess_text
from src.vectorizer import vectorize_texts, compute_similarity


RESUME_DIR = Path("data/resumes")

jd_text = """
Looking for an AI/ML engineering student skilled in Python, machine learning,
NLP, data preprocessing, SQL, and Git. Experience with internships and projects
in analytics or AI is preferred.
"""

jd_clean = preprocess_text(jd_text)

resume_texts = []
resume_files = []

for resume_file in RESUME_DIR.iterdir():
    if resume_file.suffix.lower() in [".pdf", ".docx"]:
        raw = extract_text(resume_file)
        clean = preprocess_text(raw)
        resume_texts.append(clean)
        resume_files.append(resume_file.name)

texts = [jd_clean] + resume_texts

vectorizer, matrix = vectorize_texts(texts)

scores = []

for i, name in enumerate(resume_files):
    score = compute_similarity(matrix[0], matrix[i + 1])
    scores.append((name, round(score * 100, 2)))

scores.sort(key=lambda x: x[1], reverse=True)

print("\n📊 RANKED RESUMES:\n")

for rank, (name, score) in enumerate(scores, start=1):
    print(f"{rank}. {name} → {score}% match")
