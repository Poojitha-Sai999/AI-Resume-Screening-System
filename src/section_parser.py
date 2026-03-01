import re

SECTION_KEYWORDS = {
    "skills": ["skills", "technical skills", "technologies"],
    "experience": ["experience", "internship", "work experience"],
    "projects": ["projects", "academic projects"],
    "education": ["education", "academics"]
}

def split_into_sections(text: str):

    sections = {k: "" for k in SECTION_KEYWORDS}
    lowered = text.lower()

    matches = []
    for section, keywords in SECTION_KEYWORDS.items():
        for kw in keywords:
            m = re.search(rf"\b{kw}\b", lowered)
            if m:
                matches.append((m.start(), section))

    if not matches:
        return {k: text for k in sections}

    matches.sort()

    for i, (start, sec) in enumerate(matches):
        end = matches[i+1][0] if i+1 < len(matches) else len(text)
        sections[sec] = text[start:end]

    return sections
