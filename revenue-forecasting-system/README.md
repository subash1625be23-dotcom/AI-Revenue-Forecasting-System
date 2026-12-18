# Streaming Media Revenue Forecasting System

A demonstration AI-in-production workflow that forecasts monthly streaming revenue for five fictional-market examples: India, USA, UK, Canada and Australia. The included dataset is synthetic and is not real company or market data.

## Features
- Reproducible data ingestion script
- EDA visualizations
- Baseline, Linear Regression, Random Forest and Gradient Boosting comparison
- Best-model selection using holdout MAE
- FastAPI endpoints for a country and all countries
- Unit tests for API, model and logging
- Performance timing in prediction responses
- Docker deployment

## Setup (Windows PowerShell)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
python -m src.data_ingestion
python -m src.eda
python -m src.train
python -m pytest -q
uvicorn api.main:app --reload
```
Open http://127.0.0.1:8000/docs

## API examples
POST `/predict/India`
```json
{"date":"2026-12-01","subscribers":2500,"marketing_spend":1200}
```
POST `/predict/all` accepts the same JSON and returns country-level estimates and their sum.

## Docker
```powershell
docker build -t revenue-forecast-api .
docker run -p 8000:8000 revenue-forecast-api
```

## Test suite
Windows: `run_tests.bat`
macOS/Linux: `sh run_tests.sh`

Tests use temporary data/log files where applicable. Do not use production data or production log paths for test runs.

## Important limitations
This is an educational prototype using synthetic data. Model performance is illustrative only; do not use its predictions for business decisions. For a real deployment, use a time-based validation split, persist preprocessing and country encoders as one pipeline, add drift monitoring/alerting, authentication, input schema/versioning, and production-grade structured logging.
