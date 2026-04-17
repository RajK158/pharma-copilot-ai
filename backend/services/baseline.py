import json

def load_cases():
    with open("backend/data/medical_cases.json", "r") as f:
        return json.load(f)

def keyword_match(user_input):
    cases = load_cases()
    best_match = None
    max_score = 0

    user_words = set(user_input.lower().split())

    for case in cases:
        case_words = set(case["symptoms"].lower().split())
        score = len(user_words.intersection(case_words))

        if score > max_score:
            max_score = score
            best_match = case

    if best_match:
        best_match = best_match.copy()
        best_match["score"] = max_score

    return best_match