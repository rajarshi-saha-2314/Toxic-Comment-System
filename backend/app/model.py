import pickle
from pathlib import Path

MODEL_PATH = Path(__file__).resolve().parents[1] / "models" / "toxicity_model.pkl"

_model = None
_vectorizer = None


def load_model():
    global _model, _vectorizer

    if _model is None or _vectorizer is None:
        if not MODEL_PATH.exists():
            raise FileNotFoundError(f"Model file not found at: {MODEL_PATH}")

        with open(MODEL_PATH, "rb") as f:
            _model, _vectorizer = pickle.load(f)

    return _model, _vectorizer