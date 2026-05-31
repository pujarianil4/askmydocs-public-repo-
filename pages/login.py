import streamlit as st
from core.auth import register_user, login_user
from core.auth_guard import set_session
from core.database import init_db

st.set_page_config(page_title="Login — AskMyDocs", page_icon="🔐", layout="wide")

init_db()

# Redirect if already logged in
if "user_id" in st.session_state:
    st.switch_page("pages/chat.py")

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
  * { box-sizing: border-box; margin: 0; padding: 0; }
  #MainMenu, header, footer { visibility: hidden; }
  .block-container { padding: 0 !important; max-width: 100% !important; }
  [data-testid="stAppViewContainer"] { background: #f0f9ff; }
  [data-testid="stSidebar"], [data-testid="stSidebarNav"], [data-testid="collapsedControl"] { display: none !important; }
  body { font-family: 'Inter', sans-serif; }

  .rp-nav {
    display: flex; align-items: center; justify-content: space-between;
    padding: 18px 60px;
    background: rgba(255,255,255,0.85); backdrop-filter: blur(12px);
    border-bottom: 1px solid rgba(6,182,212,0.15);
    position: sticky; top: 0; z-index: 100;
  }
  .rp-logo {
    font-size: 1.5rem; font-weight: 800;
    background: linear-gradient(90deg,#2563eb,#06b6d4);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }
  .rp-login-card {
    background: #fff; border: 1px solid rgba(37,99,235,0.12); border-radius: 20px;
    padding: 40px 40px 28px; width: 100%; text-align: center;
    box-shadow: 0 8px 40px rgba(37,99,235,0.1); margin-bottom: 12px;
  }
  .rp-login-icon {
    width: 56px; height: 56px; border-radius: 16px;
    background: linear-gradient(135deg,#2563eb,#06b6d4);
    display: flex; align-items: center; justify-content: center;
    font-size: 1.5rem; margin: 0 auto 20px;
    box-shadow: 0 4px 14px rgba(37,99,235,0.3);
  }
  .rp-login-card h2 { font-size: 1.4rem; font-weight: 800; color: #0f172a; margin-bottom: 6px; }
  .rp-login-card p { font-size: 0.875rem; color: #64748b; margin-bottom: 0; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<nav class="rp-nav">
  <div class="rp-logo">&#128221; AskMyDocs</div>
</nav>
""", unsafe_allow_html=True)

st.markdown("<div style='height:calc(50vh - 260px); min-height:40px;'></div>", unsafe_allow_html=True)

_, col, _ = st.columns([1, 1.4, 1])
with col:
    tab_login, tab_register = st.tabs(["Login", "Register"])

    with tab_login:
        st.markdown("""
        <div class="rp-login-card">
          <div class="rp-login-icon">&#128274;</div>
          <h2>Welcome back</h2>
          <p>Sign in to access your documents and chat.</p>
        </div>
        """, unsafe_allow_html=True)

        email = st.text_input("Email", placeholder="you@example.com", key="login_email", label_visibility="collapsed")
        password = st.text_input("Password", type="password", placeholder="Password", key="login_password", label_visibility="collapsed")

        if st.button("Sign In", use_container_width=True, type="primary", key="btn_login"):
            if not email or not password:
                st.error("Please fill in all fields.")
            else:
                try:
                    user = login_user(email, password)
                    set_session(user)
                    st.switch_page("pages/chat.py")
                except ValueError as e:
                    st.error(str(e))

    with tab_register:
        st.markdown("""
        <div class="rp-login-card">
          <div class="rp-login-icon">&#10024;</div>
          <h2>Create account</h2>
          <p>Upload your PDFs and start chatting instantly.</p>
        </div>
        """, unsafe_allow_html=True)

        reg_email = st.text_input("Email", placeholder="you@example.com", key="reg_email", label_visibility="collapsed")
        reg_password = st.text_input("Password", type="password", placeholder="Password (min 8 chars)", key="reg_password", label_visibility="collapsed")
        reg_confirm = st.text_input("Confirm password", type="password", placeholder="Confirm password", key="reg_confirm", label_visibility="collapsed")

        if st.button("Create Account", use_container_width=True, type="primary", key="btn_register"):
            if not reg_email or not reg_password or not reg_confirm:
                st.error("Please fill in all fields.")
            elif len(reg_password) < 8:
                st.error("Password must be at least 8 characters.")
            elif reg_password != reg_confirm:
                st.error("Passwords do not match.")
            else:
                try:
                    user = register_user(reg_email, reg_password)
                    set_session(user)
                    st.switch_page("pages/chat.py")
                except ValueError as e:
                    st.error(str(e))
