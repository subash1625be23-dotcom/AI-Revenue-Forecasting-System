from pathlib import Path
import joblib
import pandas as pd
from src.preprocessing import COUNTRY_TO_CODE

COUNTRIES = ["India", "USA", "UK", "Canada", "Australia"]

def load_model(model_path="models/best_model.joblib"):
    path = Path(model_path)
    if not path.exists():
        from src.train import train_models
        train_models()
    return joblib.load(path)

def predict_revenue(country, date, subscribers, marketing_spend,
                    model_path="models/best_model.joblib"):
    if country not in COUNTRIES:
        raise ValueError(f"Unsupported country. Choose from: {', '.join(COUNTRIES)}")
    dt = pd.Timestamp(date)
    row = pd.DataFrame([{
        "month": dt.month, "year": dt.year, "subscribers": subscribers,
        "marketing_spend": marketing_spend,
        "country_code": COUNTRY_TO_CODE[country]
    }])
    model = load_model(model_path)
    return float(model.predict(row)[0])
