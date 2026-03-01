from src.section_parser import split_into_sections
from src.scoring import score_sections_tfidf, score_sections_sbert, weighted_score

def score_resume_sections(jd_text, resume_text):

    sections = split_into_sections(resume_text)

    tfidf_scores = score_sections_tfidf(jd_text, sections)
    sbert_scores = score_sections_sbert(jd_text, sections)

    final_tfidf = weighted_score(tfidf_scores)
    final_sbert = weighted_score(sbert_scores)

    return {
        "sections": sections,
        "tfidf_scores": tfidf_scores,
        "sbert_scores": sbert_scores,
        "final_tfidf": final_tfidf,
        "final_sbert": final_sbert
    }
