from pathlib import Path
import numpy as np
import pandas as pd

COUNTRIES = ["India", "USA", "UK", "Canada", "Australia"]

def create_sample_data(output_path="data/raw/revenue.csv", seed=42):
    """Create reproducible synthetic monthly revenue data for demonstration."""
    rng = np.random.default_rng(seed)
    dates = pd.date_range("2022-01-01", periods=48, freq="MS")
    rows = []
    country_base = {"India": 12000, "USA": 42000, "UK": 22000,
                    "Canada": 16000, "Australia": 18000}
    for country in COUNTRIES:
        base = country_base[country]
        for i, date in enumerate(dates):
            seasonal = 1 + 0.12 * np.sin(2 * np.pi * date.month / 12)
            trend = 1 + 0.012 * i
            noise = rng.normal(1, 0.055)
            subscribers = int(max(100, (base / 8) * seasonal * trend * noise))
            revenue = round(base * seasonal * trend * noise, 2)
            rows.append({
                "date": date.strftime("%Y-%m-%d"),
                "country": country,
                "subscribers": subscribers,
                "marketing_spend": round(base * 0.08 * rng.uniform(0.8, 1.2), 2),
                "revenue": revenue
            })
    df = pd.DataFrame(rows)
    path = Path(output_path)
    path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(path, index=False)
    return df

def load_data(path="data/raw/revenue.csv"):
    path = Path(path)
    if not path.exists():
        return create_sample_data(path)
    return pd.read_csv(path, parse_dates=["date"])

if __name__ == "__main__":
    data = create_sample_data()
    print(f"Created {len(data)} rows in data/raw/revenue.csv")
