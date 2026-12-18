from pathlib import Path
import joblib
import pandas as pd
from sklearn.dummy import DummyRegressor
from sklearn.ensemble import RandomForestRegressor, GradientBoostingRegressor
from sklearn.linear_model import LinearRegression
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score
from sklearn.model_selection import train_test_split
from src.data_ingestion import load_data
from src.preprocessing import prepare_features

def train_models(data_path="data/raw/revenue.csv", model_dir="models",
                 results_path="data/processed/model_metrics.csv"):
    df = load_data(data_path)
    X, y = prepare_features(df)
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    models = {
        "Baseline": DummyRegressor(strategy="mean"),
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(n_estimators=120, random_state=42),
        "Gradient Boosting": GradientBoostingRegressor(random_state=42)
    }
    Path(model_dir).mkdir(parents=True, exist_ok=True)
    Path(results_path).parent.mkdir(parents=True, exist_ok=True)
    metrics = []
    trained = {}
    for name, model in models.items():
        model.fit(X_train, y_train)
        pred = model.predict(X_test)
        metrics.append({
            "model": name,
            "mae": mean_absolute_error(y_test, pred),
            "rmse": mean_squared_error(y_test, pred) ** 0.5,
            "r2": r2_score(y_test, pred)
        })
        trained[name] = model
    best_name = min([m for m in metrics if m["model"] != "Baseline"], key=lambda x: x["mae"])["model"]
    joblib.dump(trained[best_name], Path(model_dir) / "best_model.joblib")
    metrics_df = pd.DataFrame(metrics)
    metrics_df.to_csv(results_path, index=False)
    # Visual comparison requested by the peer-review rubric.
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    plot_dir = Path("visualizations")
    plot_dir.mkdir(parents=True, exist_ok=True)
    comparison = metrics_df[metrics_df["model"].isin(["Baseline", best_name])]
    plt.figure(figsize=(7, 4))
    plt.bar(comparison["model"], comparison["mae"])
    plt.ylabel("Mean Absolute Error (lower is better)")
    plt.title("Baseline vs Best Model")
    plt.tight_layout()
    plt.savefig(plot_dir / "baseline_vs_best_model.png")
    plt.close()
    return metrics_df, best_name

if __name__ == "__main__":
    metrics, best = train_models()
    print(metrics.to_string(index=False))
    print(f"Best model: {best}")
