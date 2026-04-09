"""Streamlit application entry point — monolith mode."""

import streamlit as st

st.set_page_config(
    page_title="Fin Management — Dashboard",
    page_icon="🚗",
    layout="wide",
)

from app.adapters.web.pages.home import render_home_page


def main():
    """Main entry point for the Streamlit application."""
    render_home_page()


if __name__ == "__main__":
    main()
