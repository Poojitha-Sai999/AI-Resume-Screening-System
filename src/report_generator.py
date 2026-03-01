from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer,
    Table,
    TableStyle,
)
from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet


def generate_csv(results):
    import pandas as pd

    rows = []

    for r in results:
        rows.append(
            {
                "Resume": r["name"],
                "Final Score (%)": r["final"],
                "Skill Coverage (%)": r["coverage"],
                "TF-IDF Score (%)": r["tfidf"],
                "Transformer Score (%)": r["sbert"],
                "Matched Skills": ", ".join(r["matched"]),
                "Missing Skills": ", ".join(r["missing"]),
            }
        )

    return pd.DataFrame(rows)


def generate_pdf(results, model_choice, jd_text, output_path):

    styles = getSampleStyleSheet()

    doc = SimpleDocTemplate(
        output_path,
        pagesize=A4,
    )

    story = []

    story.append(
        Paragraph(
            "<b>Resume Screening Report</b>",
            styles["Title"],
        )
    )

    story.append(Spacer(1, 20))

    story.append(
        Paragraph(
            f"<b>Ranking Model:</b> {model_choice}",
            styles["Normal"],
        )
    )

    story.append(Spacer(1, 10))

    story.append(
        Paragraph("<b>Job Description:</b>", styles["Heading2"])
    )

    story.append(
        Paragraph(jd_text.replace("\n", "<br/>"), styles["Normal"])
    )

    story.append(Spacer(1, 20))

    # -----------------------
    # Ranking Table
    # -----------------------
    table_data = [
        [
            "Rank",
            "Resume",
            "Final %",
            "Coverage %",
            "TF-IDF %",
            "Transformer %",
        ]
    ]

    for i, r in enumerate(results, start=1):
        table_data.append(
            [
                i,
                r["name"],
                r["final"],
                r["coverage"],
                r["tfidf"],
                r["sbert"],
            ]
        )

    table = Table(table_data)

    table.setStyle(
        TableStyle(
            [
                ("BACKGROUND", (0, 0), (-1, 0), colors.lightgrey),
                ("GRID", (0, 0), (-1, -1), 1, colors.grey),
            ]
        )
    )

    story.append(table)

    story.append(Spacer(1, 25))

    # -----------------------
    # Detailed Sections
    # -----------------------
    for r in results:

        story.append(
            Paragraph(
                f"<b>{r['name']}</b>",
                styles["Heading2"],
            )
        )

        story.append(
            Paragraph(
                f"Matched Skills: {', '.join(r['matched'])}",
                styles["Normal"],
            )
        )

        story.append(
            Paragraph(
                f"Missing Skills: {', '.join(r['missing'])}",
                styles["Normal"],
            )
        )

        story.append(
            Paragraph(
                f"Skill Coverage: {r['coverage']}%",
                styles["Normal"],
            )
        )

        story.append(Spacer(1, 10))

    doc.build(story)
