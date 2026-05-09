# CurrencyLens

CurrencyLens is a Streamlit-based web application for foreign exchange analytics and forecasting.

Language documents:
- English: [docs/README.en.md](docs/README.en.md)
- 中文: [docs/README.zh-CN.md](docs/README.zh-CN.md)
- 日本語: [docs/README.ja-JP.md](docs/README.ja-JP.md)

## Project Positioning

This repository is organized as a web project first.
Executable packaging is optional and only used for deployment convenience on Linux servers.

## Project Structure

- app/web_app.py: Main Streamlit web application entry
- CurrencyLens.py: Legacy compatibility launcher (kept for old commands)
- FX_Forecast.py: Packaged launcher for PyInstaller mode
- FX_Forecast.spec: Windows-oriented PyInstaller spec (dynamic package paths)
- Ubuntu_FX_Forecast.spec: Linux-oriented PyInstaller spec (dynamic package paths)
- requirements.txt: Runtime dependencies for web usage
- requirements-build.txt: Optional build-time dependencies
- scripts/run_web.ps1: Windows one-command local start script
- scripts/run_web.sh: Linux/macOS one-command local start script
- docs/: Multilingual documentation

## Quick Start

Windows PowerShell:
1. cd CurrencyLens/CurrencyLens
2. python -m venv .venv
3. .\.venv\Scripts\Activate.ps1
4. pip install -r requirements.txt
5. streamlit run app/web_app.py

Linux:
1. cd CurrencyLens/CurrencyLens
2. python3 -m venv .venv
3. source .venv/bin/activate
4. pip install -r requirements.txt
5. streamlit run app/web_app.py

## Build Executable (Optional)

Install optional build dependencies:
- pip install -r requirements-build.txt

Build for current platform:
- pyinstaller FX_Forecast.spec --clean

For detailed instructions, use the language-specific docs listed above.
