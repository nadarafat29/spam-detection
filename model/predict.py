from pathlib import Path
import joblib

model = joblib.load(Path(__file__).parent / "spam_model.pkl")

def inference(text):
    proba = model.predict_proba([text])[0]
    label = "Spam" if proba[1] >= 0.5 else "Ham"
    return label, float(max(proba))
