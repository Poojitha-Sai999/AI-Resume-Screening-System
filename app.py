import streamlit as st
import tempfile
import io

# ---------------- PROJECT IMPORTS ----------------
from src.parser import extract_text
from src.preprocess import preprocess_text
from src.section_parser import split_into_sections
from src.scoring import score_sections_tfidf, score_sections_sbert
from src.skill_extractor import extract_skills
from src.feedback import generate_feedback
from src.bias_detector import detect_bias, mask_sensitive_info
from src.explain import explain_match
from src.jd_ingestion import process_jd_image


# ---------------- CONFIG ----------------
st.set_page_config(page_title="AI Resume Screening", layout="wide")


# ---------------- HELPER FUNCTIONS ----------------

def compute_final_score(required_cov, overall_cov, semantic_score):
    return (
        0.55 * required_cov +
        0.25 * overall_cov +
        0.20 * semantic_score
    )


def strict_verdict(required_cov):
    if required_cov < 40:
        return "🔴 REJECT (Missing required skills)"
    return "🟢 STRONG MATCH"


def lenient_verdict(score):
    if score < 40:
        return "🔴 LOW MATCH"
    elif score < 70:
        return "🟠 POSSIBLE FIT"
    return "🟢 STRONG MATCH"


def confidence_label(score):
    if score < 30:
        return "Low Confidence"
    elif score < 60:
        return "Moderate Confidence"
    return "High Confidence"


# ---------------- UI ----------------

st.title("📄 AI Resume Screening & Ranking System")

mode = st.radio(
    "Evaluation Mode",
    ["Strict Hiring", "Lenient Hiring"]
)

# ---------------- JOB DESCRIPTION ----------------

st.header("Job Description")

jd_input_type = st.radio(
    "Select JD Input Type",
    ["Paste Text", "Upload Image"]
)

jd_text = ""

if jd_input_type == "Paste Text":
    jd_text = st.text_area("Paste Job Description Here")

else:
    jd_image = st.file_uploader(
        "Upload JD Image",
        type=["png", "jpg", "jpeg"]
    )

    if jd_image:
        with tempfile.NamedTemporaryFile(delete=False, suffix=".png") as tmp:
            tmp.write(jd_image.read())
            image_path = tmp.name

        jd_text = process_jd_image(image_path)

# ---------------- RESUME UPLOAD ----------------

st.header("Upload Resume")

resume_file = st.file_uploader(
    "Upload Resume (PDF/DOCX)",
    type=["pdf", "docx"]
)

# ---------------- MAIN PIPELINE ----------------

if resume_file and jd_text:

    with tempfile.NamedTemporaryFile(delete=False, suffix=".pdf") as tmp:
        tmp.write(resume_file.read())
        resume_path = tmp.name

    # ---------- TEXT ----------
    resume_raw = extract_text(resume_path)
    resume_clean = preprocess_text(resume_raw)
    jd_clean = preprocess_text(jd_text)

    # ---------- SECTIONS ----------
    sections = split_into_sections(resume_clean)

    # ---------- SCORING ----------
    tfidf_scores = score_sections_tfidf(jd_clean, sections)
    semantic_scores = score_sections_sbert(jd_clean, sections)

    section_scores = {}
    for sec in sections:
        section_scores[sec] = (
            tfidf_scores.get(sec, 0) +
            semantic_scores.get(sec, 0)
        ) / 2

    semantic_score = sum(semantic_scores.values()) / len(semantic_scores)

    # ---------- SKILLS ----------
    jd_skills = set(extract_skills(jd_clean))
    resume_skills = set(extract_skills(resume_clean))

    matched = jd_skills.intersection(resume_skills)
    missing = jd_skills.difference(resume_skills)

    required_cov = (
        (len(matched) / len(jd_skills)) * 100
        if jd_skills else 0
    )

    overall_cov = required_cov

    # ---------- FINAL SCORE ----------
    final_score = compute_final_score(
        required_cov,
        overall_cov,
        semantic_score
    )

    if mode == "Strict Hiring":
        decision = strict_verdict(required_cov)
    else:
        decision = lenient_verdict(final_score)

    # ---------------- DISPLAY ----------------

    st.header("📊 Resume Match Score")

    st.subheader(f"Final Match Score: {final_score:.2f}%")
    st.write(f"Required Skill Coverage: {required_cov:.2f}%")
    st.write(f"Overall Skill Coverage: {overall_cov:.2f}%")
    st.write(f"TF-IDF Score: {sum(tfidf_scores.values())/len(tfidf_scores):.2f}%")
    st.write(f"Semantic Score: {semantic_score:.2f}%")
    st.write("Confidence Level:", confidence_label(final_score))

    st.subheader("📈 Section Scores")
    for k, v in section_scores.items():
        st.write(f"{k.capitalize()} : {v:.2f}%")

    st.subheader("🧠 Skill Match")
    st.write("Matched Skills:", list(matched))
    st.write("Missing Skills:", list(missing))
    st.write(f"Skill Coverage: {required_cov:.2f}%")

    st.subheader("💬 Feedback")
    st.write(generate_feedback(list(matched), list(missing)))

    st.subheader("📌 Hiring Verdict")
    st.write(decision)

    # ---------------- BIAS ----------------
    st.subheader("⚖ Bias Audit")

    bias_result = detect_bias(resume_raw)
    st.write(bias_result)

    masked_resume = mask_sensitive_info(resume_raw)
    masked_clean = preprocess_text(masked_resume)
    masked_sections = split_into_sections(masked_clean)

    masked_semantic = sum(
        score_sections_sbert(jd_clean, masked_sections).values()
    ) / len(masked_sections)

    st.write(f"Score After Masking: {masked_semantic:.2f}%")
    st.write(f"Score Change: {masked_semantic - semantic_score:.2f}%")

    # ---------------- EXPLANATION ----------------
    st.subheader("🔍 Why this Resume Matched")

    explanation = explain_match(
        jd_clean,
        resume_clean,
        section_scores,
        semantic_score
    )

    matched_terms = explanation.get("matched_skills", [])
    missing_terms = explanation.get("missing_skills", [])

    st.write("The resume aligns with the job in areas such as:")
    st.write(", ".join(matched_terms) if matched_terms else "Limited alignment detected.")

    st.write("However, it lacks important areas like:")
    st.write(", ".join(missing_terms[:8]) if missing_terms else "No major gaps detected.")

    # ---------------- DOWNLOAD REPORT ----------------
    st.subheader("📄 Download Evaluation Report")

    report_text = f"""
AI Resume Screening Report
----------------------------
Final Score: {final_score:.2f}%
Required Skill Coverage: {required_cov:.2f}%
Semantic Score: {semantic_score:.2f}%

Matched Skills:
{', '.join(matched)}

Missing Skills:
{', '.join(missing)}

Verdict:
{decision}
"""

    st.download_button(
        label="Download Report",
        data=report_text,
        file_name="resume_evaluation_report.txt",
        mime="text/plain"
    )