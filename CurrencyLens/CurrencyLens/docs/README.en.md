# CurrencyLens (English)

## Overview

CurrencyLens is a web dashboard for foreign exchange analysis, built with Streamlit.
It supports data fetching from Yahoo Finance and multiple analysis modules:

- Candlestick visualization
- Daily return analysis
- Rolling statistics
- Bollinger Bands
- Linear regression price prediction
- Monte Carlo simulation
- Prophet forecasting
- Augmented Dickey-Fuller stationarity test
- Correlation matrix

## Installation

1. Create a virtual environment.
2. Activate the environment.
3. Install runtime dependencies.

Windows PowerShell:
- python -m venv .venv
- .\.venv\Scripts\Activate.ps1
- pip install -r requirements.txt

Linux/macOS:
- python3 -m venv .venv
- source .venv/bin/activate
- pip install -r requirements.txt

## Run Web Application

- streamlit run app/web_app.py

By default, Streamlit serves at http://localhost:8501.

## Optional Packaging

Packaging is optional and intended for deployment convenience.

1. Install build dependencies:
- pip install -r requirements-build.txt

2. Build executable:
- pyinstaller FX_Forecast.spec --clean

## Deployment to Linux Server

Recommended deployment mode is web service mode:

- Install system Python and runtime dependencies.
- Run Streamlit behind a process manager (such as systemd).
- Optionally put Nginx as reverse proxy.

## Security and Open Source Notes

- Do not commit local virtual environments.
- Do not commit build artifacts.
- Do not commit machine-specific absolute paths.
- Keep secrets in environment variables or local non-tracked files.
