$ErrorActionPreference = "Stop"
$root = Split-Path -Parent $PSScriptRoot
Set-Location $root

if (-not (Test-Path ".venv/Scripts/python.exe")) {
    python -m venv .venv
}

& ".venv/Scripts/Activate.ps1"
pip install -r requirements.txt
streamlit run app/web_app.py
