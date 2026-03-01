from src.parser import extract_text
from src.preprocess import preprocess_text

resume_path = "data/resumes/sample_resume.pdf"

raw_text = extract_text(resume_path)
processed = preprocess_text(raw_text)

print("RAW SAMPLE:\n", raw_text[:400])
print("\nPROCESSED SAMPLE:\n", processed[:400])
