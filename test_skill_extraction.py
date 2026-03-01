from src.parser import extract_text
from src.preprocess import preprocess_text
from src.skill_extractor import extract_skills


resume_path = "data/resumes/high_match_resume.pdf"

resume_raw = extract_text(resume_path)
resume_clean = preprocess_text(resume_raw)

skills = extract_skills(resume_clean)

print("\n🔍 EXTRACTED SKILLS:\n", skills)
