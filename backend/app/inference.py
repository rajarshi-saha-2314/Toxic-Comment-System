from app.model import load_model
from app.utils import clean_text


def predict_toxicity(text: str):
    model, vectorizer = load_model()

    cleaned_text = clean_text(text)
    text_vector = vectorizer.transform([cleaned_text])

    prediction = model.predict(text_vector)[0]

    if hasattr(model, "predict_proba"):
        probabilities = model.predict_proba(text_vector)[0]
        confidence = float(max(probabilities))
    else:
        confidence = 1.0

    label = "toxic" if int(prediction) == 1 else "non-toxic"

    return {
        "label": label,
        "confidence": round(confidence, 4)
    }