import streamlit as st
from core.auth_guard import require_auth, get_current_user, logout
from core.embedder import process_and_store_pdfs, get_indexed_documents, delete_all_documents
from core.database import init_db

st.set_page_config(page_title="Admin — AskMyDocs", page_icon="🔐", layout="wide")

init_db()
require_auth()
user = get_current_user()

SHARED_STYLES = """
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
  * { box-sizing: border-box; margin: 0; padding: 0; }
  #MainMenu, header, footer { visibility: hidden; }
  .block-container { padding: 0 !important; max-width: 100% !important; }
  [data-testid="stAppViewContainer"] { background: #f0f9ff; }
  [data-testid="stSidebar"], [data-testid="stSidebarNav"], [data-testid="collapsedControl"] { display: none !important; }
  body, .rp-page { font-family: 'Inter', sans-serif; background: #f0f9ff; color: #0f172a; }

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

  .rp-page-header {
    background: linear-gradient(135deg,#2563eb 0%,#06b6d4 100%);
    padding: 48px 60px 40px; color: #fff;
  }
  .rp-page-header h1 { font-size: 2rem; font-weight: 800; letter-spacing: -0.5px; margin-bottom: 6px; }
  .rp-page-header p { color: rgba(255,255,255,0.8); font-size: 1rem; }

  .rp-content { max-width: 900px; margin: 0 auto; padding: 40px 60px 80px; }

  .rp-card {
    background: #fff; border: 1px solid rgba(37,99,235,0.1); border-radius: 16px;
    padding: 32px; margin-bottom: 24px;
    box-shadow: 0 4px 24px rgba(0,0,0,0.05);
  }
  .rp-card-title {
    font-size: 1rem; font-weight: 700; color: #0f172a; margin-bottom: 6px;
    display: flex; align-items: center; gap: 8px;
  }
  .rp-card-sub { font-size: 0.875rem; color: #64748b; margin-bottom: 20px; }

  .rp-share-card {
    background: linear-gradient(135deg,#eff6ff,#e0f2fe); border: 1px solid rgba(37,99,235,0.2);
    border-radius: 16px; padding: 28px 32px; margin-bottom: 24px;
  }
  .rp-share-title { font-size: 1rem; font-weight: 700; color: #1e40af; margin-bottom: 6px; }
  .rp-share-sub { font-size: 0.875rem; color: #3b82f6; margin-bottom: 16px; }

  .rp-doc-item {
    display: flex; align-items: center; justify-content: space-between;
    padding: 12px 16px; background: #f8fafc; border-radius: 10px;
    border: 1px solid #e2e8f0; margin-bottom: 8px;
  }
  .rp-doc-name { font-size: 0.9rem; font-weight: 600; color: #0f172a; }
  .rp-doc-badge {
    font-size: 0.75rem; font-weight: 600; padding: 3px 10px; border-radius: 99px;
    background: linear-gradient(90deg,rgba(37,99,235,0.1),rgba(6,182,212,0.1));
    color: #2563eb; border: 1px solid rgba(37,99,235,0.2);
  }
  .rp-empty { text-align: center; color: #94a3b8; font-size: 0.9rem; padding: 24px 0; }

  .rp-danger-card {
    background: #fff5f5; border: 1px solid #fecaca; border-radius: 16px;
    padding: 32px; margin-bottom: 24px;
  }
  .rp-danger-title { font-size: 1rem; font-weight: 700; color: #dc2626; margin-bottom: 6px; }
  .rp-danger-sub { font-size: 0.875rem; color: #ef4444; margin-bottom: 20px; }
</style>
"""

st.markdown(SHARED_STYLES, unsafe_allow_html=True)

st.markdown(f"""
<nav class="rp-nav">
  <div class="rp-logo">&#128221; AskMyDocs</div>
  <div class="rp-nav-links">
    <span class="rp-nav-email">{user['email']}</span>
    <a href="/" target="_self" class="rp-btn rp-btn-outline">&#127968; Home</a>
    <a href="/chat" target="_self" class="rp-btn rp-btn-fill">&#128172; Chat</a>
  </div>
</nav>
""", unsafe_allow_html=True)

_, logout_col = st.columns([6, 1])
with logout_col:
    if st.button("Logout", key="logout_btn"):
        logout()
        st.switch_page("pages/login.py")

st.markdown("""
<div class="rp-page-header">
  <h1>&#128274; Admin Dashboard</h1>
  <p>Manage your knowledge base — upload, index, and reset PDFs.</p>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="rp-content">', unsafe_allow_html=True)

# Share link
share_url = f"http://localhost:8501/shared?token={user['share_token']}"
st.markdown("""
<div class="rp-share-card">
  <div class="rp-share-title">&#128279; Your Public Share Link</div>
  <div class="rp-share-sub">Anyone with this link can chat with your uploaded PDFs — read-only, no login required.</div>
</div>
""", unsafe_allow_html=True)
st.text_input("Share URL", value=share_url, key="share_url_display", label_visibility="collapsed")

# Upload
st.markdown("""
<div class="rp-card">
  <div class="rp-card-title">&#128194; Upload PDFs</div>
  <div class="rp-card-sub">Upload one or more PDF files to add them to your knowledge base.</div>
</div>
""", unsafe_allow_html=True)

uploaded_files = st.file_uploader(
    "Drop PDFs here",
    type=["pdf"],
    accept_multiple_files=True,
    label_visibility="collapsed",
)

if uploaded_files and st.button("⚙️ Process & Index PDFs", type="primary", use_container_width=True):
    with st.spinner("Processing PDFs... this may take a moment"):
        try:
            result = process_and_store_pdfs(uploaded_files, user["id"])
            if result["num_chunks"] > 0:
                st.success(f"✅ Indexed {result['num_chunks']} chunks from {result['num_files']} file(s).")
            for warning in result.get("warnings", []):
                st.warning(f"⚠️ {warning}")
            if result["num_chunks"] == 0 and not result.get("warnings"):
                st.warning("No text could be extracted from the uploaded files.")
        except Exception as e:
            st.error(f"Error: {str(e)}")

# Indexed docs
st.markdown("""
<div class="rp-card" style="margin-top:24px;">
  <div class="rp-card-title">&#128218; Indexed Documents</div>
  <div class="rp-card-sub">All PDFs currently indexed in your knowledge base.</div>
</div>
""", unsafe_allow_html=True)

docs = get_indexed_documents(user["id"])
if docs:
    for doc in docs:
        st.markdown(f"""
        <div class="rp-doc-item">
          <span class="rp-doc-name">&#128196; {doc['name']}</span>
          <span class="rp-doc-badge">{doc['chunks']} chunks</span>
        </div>
        """, unsafe_allow_html=True)
else:
    st.markdown('<div class="rp-empty">No documents indexed yet. Upload PDFs above to get started.</div>', unsafe_allow_html=True)

# Danger zone
st.markdown("""
<div class="rp-danger-card" style="margin-top:32px;">
  <div class="rp-danger-title">&#128465; Danger Zone</div>
  <div class="rp-danger-sub">This will permanently delete all your indexed documents and reset your knowledge base.</div>
</div>
""", unsafe_allow_html=True)

if st.button("🗑️ Delete All & Reset Knowledge Base", use_container_width=True):
    try:
        delete_all_documents(user["id"])
        st.success("Your knowledge base has been cleared.")
        st.rerun()
    except Exception as e:
        st.error(f"Error: {str(e)}")

st.markdown('</div>', unsafe_allow_html=True)
