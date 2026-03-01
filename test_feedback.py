from src.parser import extract_text
from src.preprocess import preprocess_text
from src.feedback import compare_skills, generate_feedback


resume_path = "data/resumes/high_match_resume.pdf"

jd_text = """
Looking for an AI/ML engineering student skilled in Python, machine learning,
NLP, SQL, Git, PyTorch, and cloud tools.
"""

resume_raw = extract_text(resume_path)
resume_clean = preprocess_text(resume_raw)
jd_clean = preprocess_text(jd_text)

matched, missing = compare_skills(jd_clean, resume_clean)

print("\n✅ MATCHED SKILLS:", matched)
print("⚠️ MISSING SKILLS:", missing)
print("\n💡 FEEDBACK:")
print(generate_feedback(missing))
