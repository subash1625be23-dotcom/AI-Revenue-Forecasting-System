import pandas as pd

FEATURES = ["month", "year", "subscribers", "marketing_spend", "country_code"]
COUNTRY_ORDER = ["Australia", "Canada", "India", "UK", "USA"]
COUNTRY_TO_CODE = {country: index for index, country in enumerate(COUNTRY_ORDER)}

def prepare_features(df):
    data = df.copy()
    data["date"] = pd.to_datetime(data["date"])
    data["month"] = data["date"].dt.month
    data["year"] = data["date"].dt.year
    data["country_code"] = data["country"].map(COUNTRY_TO_CODE)
    if data["country_code"].isna().any():
        raise ValueError("Dataset contains an unsupported country")
    return data[FEATURES], data["revenue"]
