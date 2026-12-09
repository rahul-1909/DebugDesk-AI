"""Shared visual theme for DebugDesk AI."""
import streamlit as st

_CSS = """
<style>
@import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=JetBrains+Mono:wght@400;500&display=swap');
html, body, [class*="css"], .stApp { font-family: 'Inter', sans-serif; }
code, pre, .stCode { font-family: 'JetBrains Mono', monospace !important; }
.stApp { background: radial-gradient(900px 380px at 85% -120px, rgba(245,165,36,.08), transparent 70%), #0d0e10; }
h1, h2, h3 { letter-spacing: -0.02em; font-weight: 600; }
h1 { font-size: 2.1rem; }
.stButton > button, .stDownloadButton > button { border-radius: 8px; font-weight: 600; border: 1px solid #2a2d33; }
.stButton > button[kind="primary"] { background: #f5a524; color: #0d0e10; border-color: #f5a524; }
.stButton > button[kind="primary"]:hover { background: #ffb940; border-color: #ffb940; color: #0d0e10; }
[data-testid="stSidebar"] { border-right: 1px solid #23262b; }
textarea, input, [data-baseweb="select"] > div { border-radius: 8px !important; }
[data-testid="stMetric"] { background: #15171a; border: 1px solid #23262b; border-radius: 10px; padding: 12px 14px; }
</style>
"""

def apply_theme() -> None:
    st.markdown(_CSS, unsafe_allow_html=True)
