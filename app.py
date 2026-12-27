"""Entry point of the dashboard. Run with: streamlit run app.py"""
import streamlit as st

from src.auth_views import render_auth
from src.config import APP_TITLE
from src.data_loader import load_sales_data
from src.database import init_db
from src.views import about, explore, overview, predict

PAGES = {
    "Overview": overview.render,
    "Explore": explore.render,
    "Predict (simulated)": predict.render,
    "About the data": about.render,
}


def main():
    st.set_page_config(page_title=APP_TITLE, page_icon="📊", layout="wide")
    init_db()

    if "user" not in st.session_state:
        st.session_state.user = None

    # Users must log in before accessing the dashboard
    if st.session_state.user is None:
        render_auth()
        return

    with st.sidebar:
        st.write(f"Logged in as **{st.session_state.user}**")
        page = st.radio("Navigate", list(PAGES))
        if st.button("Log out"):
            st.session_state.user = None
            st.rerun()

    st.title(APP_TITLE)
    PAGES[page](load_sales_data())


main()
