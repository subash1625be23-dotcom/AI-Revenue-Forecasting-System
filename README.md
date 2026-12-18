# AI Revenue Forecasting System

An end-to-end machine learning project for forecasting streaming revenue across multiple countries using historical sample data.

## Project Overview

The AI Revenue Forecasting System uses machine learning models to estimate revenue based on country, date, subscriber count, and marketing spend. It provides REST API endpoints through FastAPI for country-specific and all-country predictions.

**Note:** The included dataset is synthetic sample data created for educational and demonstration purposes. It does not represent actual company revenue.

## Key Features

- Data ingestion and preprocessing
- Exploratory Data Analysis (EDA) with visualizations
- Comparison of multiple machine learning models
- Baseline versus best-model performance visualization
- Country-specific revenue predictions
- Predictions for all supported countries
- FastAPI-based REST API
- Unit tests for API, model, and logging
- Performance monitoring
- Docker support

## Technology Stack

- Python
- Pandas and NumPy
- Scikit-learn
- FastAPI
- Pytest
- Matplotlib and Seaborn
- Docker

## Supported Countries

- India
- USA
- UK
- Canada
- Australia

## Project Structure

```text
revenue-forecasting-system/
├── api/
├── data/
│   ├── raw/
│   └── processed/
├── src/
├── tests/
├── visualizations/
├── Dockerfile
├── requirements.txt
├── run_tests.bat
├── run_tests.sh
└── README.md
```

## Installation and Setup

Clone the repository:

```bash
git clone https://github.com/subash1625be23-dotcom/AI-Revenue-Forecasting-System.git
cd AI-Revenue-Forecasting-System/revenue-forecasting-system
```

Create and activate a virtual environment:

```bash
python -m venv venv
```

Windows PowerShell:

```powershell
.\venv\Scripts\Activate.ps1
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Run the API

```bash
uvicorn api.main:app --reload
```

Open the interactive API documentation:

http://127.0.0.1:8000/docs

## API Endpoints

**Country-specific prediction**

```http
POST /predict/India
```

**All-country prediction**

```http
POST /predict/all
```

Example request body:

```json
{
  "date": "2026-12-01",
  "subscribers": 2500,
  "marketing_spend": 1200
}
```

## Run Tests

Windows:

```powershell
.\run_tests.bat
```

## Run with Docker

Build the Docker image:

```bash
docker build -t revenue-forecasting-system .
```

Run the container:

```bash
docker run -p 8000:8000 revenue-forecasting-system
```

Then open http://127.0.0.1:8000/docs.

## Project Purpose

This project demonstrates an end-to-end machine learning workflow, from data ingestion and model training to API deployment, testing, and performance monitoring.

## Author

**Swati Chaudhary**

GitHub: https://github.com/swati1623be23
