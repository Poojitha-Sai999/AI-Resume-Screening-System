import re

# Master skill database (expandable)
SKILL_DB = {
    "python","java","c","c++","javascript","typescript",
    "react","angular","vue","nodejs","node","express",
    "django","flask","spring","springboot",
    "sql","mysql","postgresql","mongodb","nosql",
    "rest","rest api","apis","graphql",
    "git","github","gitlab",
    "docker","kubernetes","k8s",
    "aws","gcp","azure","cloud",
    "machine learning","deep learning","nlp","ai",
    "scikit-learn","pandas","numpy","tensorflow","pytorch",
    "data structures","algorithms","oop","system design",
    "ci/cd","jenkins","devops"
}

# normalize tokens
NORMALIZATION = {
    "node.js":"nodejs",
    "node js":"nodejs",
    "restful":"rest",
    "restful api":"rest api",
    "apis":"rest api",
    "ci cd":"ci/cd",
    "amazon web services":"aws",
    "google cloud":"gcp",
}


def normalize(text: str) -> str:
    text = text.lower()

    for k,v in NORMALIZATION.items():
        text = text.replace(k, v)

    text = re.sub(r'[^a-z0-9+/ ]', ' ', text)
    text = re.sub(r'\s+', ' ', text)

    return text


def extract_skills(text: str):

    text = normalize(text)

    found = set()

    for skill in SKILL_DB:
        pattern = r'\b' + re.escape(skill) + r'\b'
        if re.search(pattern, text):
            found.add(skill)

    return sorted(found)
