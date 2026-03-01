from src.semantic_matcher import semantic_similarity

t1 = "I built machine learning models for NLP tasks using Python"
t2 = "Worked on artificial intelligence systems and text processing"

score = semantic_similarity(t1, t2)

print("Semantic similarity:", round(score * 100, 2), "%")
