from src.parser import extract_text
from src.preprocess import preprocess_text
from src.section_parser import split_into_sections
from src.scoring import score_sections, weighted_final_score


resume_path = "data/resumes/high_match_resume.pdf"

jd_text = """
Looking for an AI/ML engineering student skilled in Python, machine learning,
NLP, data preprocessing, SQL, and Git. Experience with internships and projects
in analytics or AI is preferred.
"""


# -----------------------------
# Extract resume
# -----------------------------
resume_raw = extract_text(resume_path)

# -----------------------------
# Split into sections FIRST (RAW)
# -----------------------------
sections_raw = split_into_sections(resume_raw)

# -----------------------------
# Debug: show how much text each section has
# -----------------------------
print("\n--- DEBUG: SECTION CONTENT LENGTHS ---\n")
for k, v in sections_raw.items():
    print(k, "=>", len(v))

# -----------------------------
# Preprocess each section separately
# -----------------------------
sections = {
    k: preprocess_text(v) for k, v in sections_raw.items()
}

# -----------------------------
# Preprocess JD
# -----------------------------
jd_clean = preprocess_text(jd_text)

# -----------------------------
# Score each section
# -----------------------------
section_scores = score_sections(jd_clean, sections)

final_score = weighted_final_score(section_scores)

# -----------------------------
# Print results
# -----------------------------
print("\n📊 SECTION SCORES:\n")

for k, v in section_scores.items():
    print(f"{k}: {round(v * 100, 2)}%")

print("\n⭐ FINAL WEIGHTED SCORE:", round(final_score * 100, 2), "%")

