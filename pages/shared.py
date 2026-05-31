import streamlit as st
from core.retriever import get_answer
from core.database import get_user_by_token, init_db

st.set_page_config(page_title="Shared Chat — AskMyDocs", page_icon="🔗", layout="wide")

init_db()

token = st.query_params.get("token", "")

if not token:
    st.error("No share token provided. Ask the owner for their share link.")
    st.stop()

owner = get_user_by_token(token)

if not owner:
    st.error("Invalid or expired share link.")
    st.stop()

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
  .rp-badge {
    font-size: 0.8rem; font-weight: 600; padding: 5px 14px; border-radius: 99px;
    background: linear-gradient(90deg,rgba(37,99,235,0.1),rgba(6,182,212,0.1));
    border: 1px solid rgba(37,99,235,0.2); color: #2563eb;
  }
  .rp-btn {
    display: inline-block; padding: 9px 22px; border-radius: 8px;
    font-size: 0.9rem; font-weight: 600; text-decoration: none; transition: all 0.2s;
  }
  .rp-btn-fill {
    background: linear-gradient(90deg,#2563eb,#06b6d4); color: #fff; border: none;
    box-shadow: 0 4px 14px rgba(37,99,235,0.3);
  }

  .rp-chat-header { text-align: center; padding: 40px 60px 24px; background: #f0f9ff; }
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
  }
  [data-testid="stChatMessageContent"] p {
    font-size: 0.95rem !important; line-height: 1.7 !important; color: #1e293b !important;
  }
  [data-testid="stChatInput"] {
    border-radius: 14px !important; border: 1.5px solid rgba(37,99,235,0.2) !important;
    box-shadow: 0 4px 20px rgba(37,99,235,0.08) !important;
  }
</style>
""", unsafe_allow_html=True)

st.markdown(f"""
<nav class="rp-nav">
  <div class="rp-logo">&#128221; AskMyDocs</div>
  <div style="display:flex;align-items:center;gap:12px;">
    <span class="rp-badge">&#128279; Shared by {owner['email']}</span>
    <a href="/login" target="_self" class="rp-btn rp-btn-fill">&#10024; Create Your Own</a>
  </div>
</nav>
""", unsafe_allow_html=True)

st.markdown(f"""
<div class="rp-chat-header">
  <h1>&#128172; Shared <span class="rp-grad-text">Knowledge Base</span></h1>
  <p>You're chatting with documents shared by {owner['email']}. Read-only — no login needed.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="rp-chat-wrap">', unsafe_allow_html=True)

session_key = f"shared_messages_{token}"
if session_key not in st.session_state:
    st.session_state[session_key] = []

for message in st.session_state[session_key]:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Ask something about these documents..."):
    st.session_state[session_key].append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        with st.spinner("Thinking..."):
            result = get_answer(prompt, owner["id"])
            st.markdown(result["answer"])

    st.session_state[session_key].append({
        "role": "assistant",
        "content": result["answer"],
    })

st.markdown('</div>', unsafe_allow_html=True)
