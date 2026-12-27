"""Login and signup screens shown before the dashboard is accessible."""
import streamlit as st

from src.database import create_user, get_user_by_username, user_exists
from src.security import hash_password, verify_password
from src.validators import validate_login, validate_signup


def render_auth():
    st.title("E-commerce Sales Analytics")
    st.caption("Log in or create an account to access the dashboard.")
    login_tab, signup_tab = st.tabs(["Login", "Sign up"])
    with login_tab:
        _render_login()
    with signup_tab:
        _render_signup()


def _render_login():
    with st.form("login_form"):
        username = st.text_input("Username").strip()
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log in")

    if not submitted:
        return

    errors = validate_login(username, password)
    if errors:
        for error in errors:
            st.error(error)
        return

    user = get_user_by_username(username)
    if user and verify_password(password, user["password_hash"]):
        st.session_state.user = user["username"]
        st.rerun()
    st.error("Invalid username or password.")


def _render_signup():
    with st.form("signup_form"):
        username = st.text_input("Username", help="3 to 20 characters").strip()
        email = st.text_input("Email").strip()
        password = st.text_input("Password", type="password", help="At least 8 characters, with a letter and a digit")
        confirm = st.text_input("Confirm password", type="password")
        submitted = st.form_submit_button("Create account")

    if not submitted:
        return

    errors = validate_signup(username, email, password, confirm)
    if errors:
        for error in errors:
            st.error(error)
        return

    if user_exists(username, email):
        st.error("That username or email is already registered.")
        return

    if create_user(username, email, hash_password(password)):
        st.success("Account created. Please switch to the Login tab and log in.")
    else:
        st.error("That username or email is already registered.")
