import numpy as np
from sklearn.linear_model import LinearRegression
from src.data_ingestion import create_sample_data
from src.preprocessing import prepare_features

def test_model_trains_and_predicts(tmp_path):
    data = create_sample_data(tmp_path / "sample.csv")
    X, y = prepare_features(data)
    model = LinearRegression().fit(X, y)
    predictions = model.predict(X.iloc[:4])
    assert len(predictions) == 4
    assert np.isfinite(predictions).all()
