import os
import bcrypt
import streamlit as st


def _check_password(username: str, password: str) -> bool:
    correct_username = os.getenv("ADMIN_USERNAME", "")
    stored_hash = os.getenv("ADMIN_PASSWORD_HASH", "").encode()
    if username != correct_username:
        return False
    try:
        return bcrypt.checkpw(password.encode(), stored_hash)
    except Exception:
        return False


def login_page():
    st.title("DataView")
    st.subheader("Please log in to continue")

    with st.form("login_form"):
        username = st.text_input("Username")
        password = st.text_input("Password", type="password")
        submitted = st.form_submit_button("Log In")

    if submitted:
        if _check_password(username, password):
            st.session_state["logged_in"] = True
            st.rerun()
        else:
            st.error("Invalid username or password.")


def logout():
    st.session_state.clear()
    st.rerun()


def require_login():
    """Call at the top of every page. Stops execution and shows login if not authenticated."""
    if not st.session_state.get("logged_in"):
        login_page()
        st.stop()
