"""Vercel에서 두 Streamlit 실습을 여는 ASGI 진입점."""

from pathlib import Path

import streamlit as st

app = st.App(Path(__file__).with_name("vercel_pages.py"))
