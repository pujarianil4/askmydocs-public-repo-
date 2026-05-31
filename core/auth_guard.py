import streamlit as st


def require_auth() -> None:
    """Redirect to login page if no active session. Call at the top of protected pages."""
    if "user_id" not in st.session_state:
        st.switch_page("pages/login.py")
        st.stop()


def get_current_user() -> dict:
    return {
        "id": st.session_state.user_id,
        "email": st.session_state.user_email,
        "share_token": st.session_state.share_token,
    }


def set_session(user: dict) -> None:
    """Store user dict (keys: id, email, share_token) in session state."""
    st.session_state.user_id = user["id"]
    st.session_state.user_email = user["email"]
    st.session_state.share_token = user["share_token"]


def logout() -> None:
    for key in ["user_id", "user_email", "share_token"]:
        st.session_state.pop(key, None)
