import json
from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity

model = SentenceTransformer("sentence-transformers/all-MiniLM-L6-v2")

def load_cases():
    with open("backend/data/medical_cases.json", "r") as f:
        return json.load(f)

def semantic_match(user_input):
    cases = load_cases()
    case_texts = [case["symptoms"] for case in cases]

    user_embedding = model.encode([user_input])
    case_embeddings = model.encode(case_texts)

    scores = cosine_similarity(user_embedding, case_embeddings)[0]
    best_index = scores.argmax()

    best_case = cases[best_index].copy()
    best_case["score"] = float(scores[best_index])
    return best_case