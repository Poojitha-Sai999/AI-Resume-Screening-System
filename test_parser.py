from src.parser import extract_text

resume_path = "data/resumes/sample_resume.pdf"  # change to your file
text = extract_text(resume_path)

print(text[:1000])
