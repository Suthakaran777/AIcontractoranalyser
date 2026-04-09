from .cuad_loader import load_cuad
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
import pickle

print("Loading CUAD dataset...")

clauses, labels = load_cuad("dataset/cuad_train.json")
print("Total clauses:", len(clauses))

# 🔥 Reduce training time
clauses = clauses[:4000]
labels = labels[:4000]

print("Vectorizing...")

vectorizer = TfidfVectorizer(max_features=3000)
X = vectorizer.fit_transform(clauses)

print("Training ML model...")

model = LogisticRegression(max_iter=200)
model.fit(X, labels)

# ✅ Save model
with open("models/risk_model.pkl", "wb") as f:
    pickle.dump(model, f)

with open("models/vectorizer.pkl", "wb") as f:
    pickle.dump(vectorizer, f)

print("✅ MODEL TRAINING COMPLETED & SAVED")