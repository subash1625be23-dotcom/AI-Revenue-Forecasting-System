import pytest
import pandas as pd
from sklearn.linear_model import LinearRegression
from fastapi.testclient import TestClient
from api.main import app
import src.predict as prediction_module
import api.main as api_module
from src.data_ingestion import create_sample_data
from src.preprocessing import prepare_features
from src.logger import get_logger

@pytest.fixture
def client(tmp_path, monkeypatch):
    # Build an in-memory test model; never read/write the production model directory.
    sample = create_sample_data(tmp_path / "test_data" / "revenue.csv")
    X, y = prepare_features(sample)
    test_model = LinearRegression().fit(X, y)
    monkeypatch.setattr(prediction_module, "load_model", lambda model_path=None: test_model)
    # Redirect API logs to a temporary test-only file.
    monkeypatch.setattr(api_module, "logger", get_logger(
        "isolated_api_test_logger", str(tmp_path / "test_logs" / "api.log")
    ))
    return TestClient(app)
