"""Legacy compatibility launcher.

This file is kept to support existing commands such as:
streamlit run CurrencyLens.py
"""

from app.web_app import *  # noqa: F401,F403