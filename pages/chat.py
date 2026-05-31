import streamlit as st
from core.retriever import get_answer
from core.auth_guard import require_auth, get_current_user, logout
from core.database import init_db

st.set_page_config(page_title="Chat — AskMyDocs", page_icon="💬", layout="wide")

init_db()
require_auth()
user = get_current_user()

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
  .rp-nav-links { display: flex; gap: 12px; align-items: center; }
  .rp-nav-email { font-size: 0.85rem; color: #64748b; font-family: Inter, sans-serif; }
  .rp-btn {
    display: inline-block; padding: 9px 22px; border-radius: 8px;
    font-size: 0.9rem; font-weight: 600; text-decoration: none; transition: all 0.2s;
  }
  .rp-btn-outline { border: 1.5px solid #2563eb; color: #2563eb; background: transparent; }
  .rp-btn-outline:hover { background: #eff6ff; }
  .rp-btn-fill {
    background: linear-gradient(90deg,#2563eb,#06b6d4); color: #fff; border: none;
    box-shadow: 0 4px 14px rgba(37,99,235,0.3);
  }

  .rp-chat-header {
    text-align: center; padding: 40px 60px 24px; background: #f0f9ff;
  }
  .rp-chat-header h1 { font-size: 1.8rem; font-weight: 800; color: #0f172a; letter-spacing: -0.5px; margin-bottom: 6px; }
  .rp-chat-header p { font-size: 0.95rem; color: #64748b; }
  .rp-grad-text {
    background: linear-gradient(90deg,#2563eb,#06b6d4);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }

  .rp-chat-wrap { max-width: 800px; margin: 0 auto; padding: 0 24px 120px; }

  [data-testid="stChatMessage"] {
    background: #fff !important; border: 1px solid rgba(37,99,235,0.08) !important;
    border-radius: 14px !important; padding: 16px 20px !important;
    margin-bottom: 12px !important; box-shadow: 0 2px 12px rgba(0,0,0,0.04) !important;
    font-family: 'Inter', sans-serif !important;
  }
  [data-testid="stChatMessageContent"] p {
    font-size: 0.95rem !important; line-height: 1.7 !important; color: #1e293b !important;
  }
  [data-testid="stChatInput"] {
    border-radius: 14px !important; border: 1.5px solid rgba(37,99,235,0.2) !important;
    font-family: 'Inter', sans-serif !important; box-shadow: 0 4px 20px rgba(37,99,235,0.08) !important;
  }
  [data-testid="stChatInput"]:focus-within {
    border-color: #2563eb !important; box-shadow: 0 4px 20px rgba(37,99,235,0.15) !important;
  }
  .rp-clear-btn { max-width: 800px; margin: 0 auto; padding: 0 24px 16px; }
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<nav class="rp-nav">
  <div class="rp-logo">&#128221; AskMyDocs</div>
  <div class="rp-nav-links">
    <span class="rp-nav-email">{user['email']}</span>
    <a href="/" target="_self" class="rp-btn rp-btn-outline">&#127968; Home</a>
    <a href="/admin" target="_self" class="rp-btn rp-btn-fill">&#128274; Admin</a>
  </div>
</nav>
""", unsafe_allow_html=True)

_, logout_col = st.columns([6, 1])
with logout_col:
    if st.button("Logout", key="logout_btn"):
        logout()
        st.switch_page("pages/login.py")

st.markdown("""
<div class="rp-chat-header">
  <h1>&#128172; Ask <span class="rp-grad-text">Anything</span></h1>
  <p>Chat with your documents or ask anything — powered by Groq &amp; LangChain.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="rp-chat-wrap">', unsafe_allow_html=True)

if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask a question or just say hi..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = get_answer(prompt, user["id"])
            st.markdown(result["answer"])

    st.session_state.messages.append({
        "role": "assistant",
        "content": result["answer"],
    })

st.markdown('</div>', unsafe_allow_html=True)

if st.session_state.messages:
    st.markdown('<div class="rp-clear-btn">', unsafe_allow_html=True)
    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.rerun()
    st.markdown('</div>', unsafe_allow_html=True)
