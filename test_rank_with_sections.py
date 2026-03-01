from pathlib import Path

from src.parser import extract_text
from src.preprocess import preprocess_text
from src.section_parser import split_into_sections
from src.scoring import score_sections, weighted_final_score


RESUME_DIR = Path("data/resumes")

jd_text = """
Looking for an AI/ML engineering student skilled in Python, machine learning,
NLP, data preprocessing, SQL, and Git. Experience with internships and projects
in analytics or AI is preferred.
"""

jd_clean = preprocess_text(jd_text)

results = []

for resume_file in RESUME_DIR.iterdir():
    if resume_file.suffix.lower() in [".pdf", ".docx"]:

        resume_raw = extract_text(resume_file)

        sections_raw = split_into_sections(resume_raw)

        sections = {
            k: preprocess_text(v) for k, v in sections_raw.items()
        }

        section_scores = score_sections(jd_clean, sections)

        final_score = weighted_final_score(section_scores)

        results.append(
            (
                resume_file.name,
                round(final_score * 100, 2),
                section_scores,
            )
        )

results.sort(key=lambda x: x[1], reverse=True)

print("\n📊 RANKED RESUMES (SECTION-WISE):\n")

for i, (name, score, sec_scores) in enumerate(results, start=1):
    print(f"{i}. {name} → {score}%")

    for k, v in sec_scores.items():
        print(f"   {k}: {round(v*100,2)}%")

    print()
