import pickle

# Load model
with open("models/risk_model.pkl", "rb") as f:
    model = pickle.load(f)

with open("models/vectorizer.pkl", "rb") as f:
    vectorizer = pickle.load(f)


def classify_risk(clause):

    # Convert text → vector
    X = vectorizer.transform([clause])

    prediction = model.predict(X)[0]

    # 🔥 Convert CUAD → Risk
    high_keywords = [
        "terminate",
        "liability",
        "indemnity",
        "penalty",
        "breach",
        "default"
    ]

    for word in high_keywords:
        if word in clause.lower():
            return "HIGH RISK"

    return "LOW RISK"