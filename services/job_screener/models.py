import joblib
import xgboost as xgb
from sentence_transformers import SentenceTransformer
from functools import lru_cache
from pathlib import Path

from sklearn.preprocessing import LabelEncoder
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification


MODELS_DIR = Path(__file__).parent / "models"


@lru_cache(maxsize=1)
def get_sbert():
    """Loads and caches the SentenceTransformer model."""
    return SentenceTransformer('all-MiniLM-L6-v2')


@lru_cache(maxsize=1)
def get_xgb():
    """
    Loads and caches the XGBoost model from a joblib file.
    Uses the global MODELS_DIR constant.
    """
    model_path = MODELS_DIR / "matching_model.joblib"

    if not model_path.exists():
        raise FileNotFoundError(f"Model file not found at: {model_path}")

    # Load the model using joblib
    model = joblib.load(model_path)
    return model


@lru_cache(maxsize=1)
def get_tokenizer():
    tokenizer = DistilBertTokenizer.from_pretrained(MODELS_DIR / "distilbert_classifier")
    return tokenizer

@lru_cache(maxsize=1)
def get_classifier():
    classifier = DistilBertForSequenceClassification.from_pretrained(MODELS_DIR / "distilbert_classifier")
    return classifier

@lru_cache(maxsize=1)
def get_label_encoder():
    model_path = MODELS_DIR / "label_encoder.joblib"
    return joblib.load(model_path)


if __name__ == "__main__":
    sbert = get_sbert()
    classifier = get_xgb()
    print("Models loaded successfully.")