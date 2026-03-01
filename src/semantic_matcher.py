from sentence_transformers import SentenceTransformer, util

model = SentenceTransformer("all-MiniLM-L6-v2")


def semantic_similarity(text1, text2):
    emb1 = model.encode(text1, convert_to_tensor=True)
    emb2 = model.encode(text2, convert_to_tensor=True)

    score = util.cos_sim(emb1, emb2).item()

    # convert -1..1  →  0..1
    score = (score + 1) / 2

    if score < 0:
        score = 0
    if score > 1:
        score = 1

    return float(score)
