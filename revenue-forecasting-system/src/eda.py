from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns
from src.data_ingestion import load_data

def create_eda(data_path="data/raw/revenue.csv", output_dir="visualizations"):
    df = load_data(data_path)
    out = Path(output_dir)
    out.mkdir(parents=True, exist_ok=True)
    df["date"] = __import__("pandas").to_datetime(df["date"])
    plt.figure(figsize=(10, 5))
    sns.lineplot(data=df, x="date", y="revenue", hue="country")
    plt.title("Monthly Revenue by Country")
    plt.tight_layout()
    plt.savefig(out / "revenue_trends.png")
    plt.close()
    plt.figure(figsize=(8, 5))
    sns.boxplot(data=df, x="country", y="revenue")
    plt.title("Revenue Distribution by Country")
    plt.tight_layout()
    plt.savefig(out / "revenue_distribution.png")
    plt.close()
    plt.figure(figsize=(7, 5))
    sns.heatmap(df[["subscribers", "marketing_spend", "revenue"]].corr(),
                annot=True, cmap="Blues")
    plt.title("Feature Correlation")
    plt.tight_layout()
    plt.savefig(out / "correlation_heatmap.png")
    plt.close()

if __name__ == "__main__":
    create_eda()
