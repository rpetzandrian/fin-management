"""Streamlit application entry point."""

from app.adapters.web.pages.home import render_home_page


def main():
    """Main entry point for the Streamlit application."""
    render_home_page()


if __name__ == "__main__":
    main()
