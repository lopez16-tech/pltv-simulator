"""Streamlit wrapper for the PLTV Simulator.

The simulator is a single HTML file (index.html) that runs entirely in the
browser. This script embeds it so the app can be hosted on Streamlit Community
Cloud. Uploaded files are read by the browser and are never sent to Streamlit.
"""
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="PLTV Simulator", layout="wide", initial_sidebar_state="collapsed")

st.markdown(
    """
    <style>
      #MainMenu, footer, header[data-testid="stHeader"] {visibility: hidden; height: 0;}
      .block-container {padding: 0 !important; max-width: 100% !important;}
    </style>
    """,
    unsafe_allow_html=True,
)

html = (Path(__file__).parent / "index.html").read_text(encoding="utf-8")
components.html(html, height=950, scrolling=True)
