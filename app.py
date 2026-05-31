import streamlit as st
from core.database import init_db

init_db()

st.set_page_config(
    page_title="AskMyDocs",
    page_icon="🧠",
    layout="wide",
)

# Hide Streamlit chrome + sidebar
st.markdown("""
<style>
    #MainMenu, header, footer { visibility: hidden; }
    .block-container { padding: 0 !important; max-width: 100% !important; }
    [data-testid="stAppViewContainer"] { background: #f0f9ff; }
    [data-testid="stSidebar"] { display: none !important; }
    [data-testid="stSidebarNav"] { display: none !important; }
    [data-testid="collapsedControl"] { display: none !important; }
</style>
""", unsafe_allow_html=True)

st.markdown("""
<style>
  @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700;800;900&display=swap');
  * { box-sizing: border-box; margin: 0; padding: 0; }
  .rp-page { font-family: 'Inter', sans-serif; background: #f0f9ff; color: #0f172a; }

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
  .rp-nav-links { display: flex; gap: 12px; }
  .rp-btn {
    display: inline-block; padding: 9px 22px; border-radius: 8px;
    font-size: 0.9rem; font-weight: 600; text-decoration: none; cursor: pointer; transition: all 0.2s;
  }
  .rp-btn-outline { border: 1.5px solid #2563eb; color: #2563eb; background: transparent; }
  .rp-btn-outline:hover { background: #eff6ff; }
  .rp-btn-fill {
    background: linear-gradient(90deg,#2563eb,#06b6d4); color: #fff; border: none;
    box-shadow: 0 4px 14px rgba(37,99,235,0.3);
  }
  .rp-btn-fill:hover { opacity: 0.9; transform: translateY(-1px); }

  .rp-hero {
    text-align: center; padding: 100px 60px 80px; position: relative; overflow: hidden;
  }
  .rp-hero::before {
    content: ''; position: absolute; top: -100px; left: 50%; transform: translateX(-50%);
    width: 800px; height: 500px;
    background: radial-gradient(ellipse, rgba(37,99,235,0.1) 0%, transparent 70%);
    pointer-events: none;
  }
  .rp-hero-badge {
    display: inline-block; padding: 5px 16px;
    background: linear-gradient(90deg,rgba(37,99,235,0.1),rgba(6,182,212,0.1));
    border: 1px solid rgba(37,99,235,0.2); border-radius: 99px;
    font-size: 0.8rem; font-weight: 600; color: #2563eb; margin-bottom: 24px; letter-spacing: 0.5px;
  }
  .rp-hero h1 {
    font-size: clamp(2.5rem,5vw,4rem); font-weight: 900; line-height: 1.15;
    letter-spacing: -1.5px; color: #0f172a; margin-bottom: 20px;
  }
  .rp-grad-text {
    background: linear-gradient(90deg,#2563eb,#06b6d4);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }
  .rp-hero p { font-size: 1.2rem; color: #64748b; max-width: 560px; margin: 0 auto 40px; line-height: 1.7; text-align: center; }
  .rp-hero-btns { display: flex; gap: 14px; justify-content: center; flex-wrap: wrap; }
  .rp-btn-lg { padding: 14px 32px; font-size: 1rem; border-radius: 10px; }

  .rp-section { padding: 80px 60px; max-width: 1100px; margin: 0 auto; text-align: center; }
  .rp-section-label {
    text-align: center; font-size: 0.8rem; font-weight: 700;
    letter-spacing: 2px; text-transform: uppercase; color: #06b6d4; margin-bottom: 12px;
  }
  .rp-section-title {
    text-align: center; font-size: clamp(1.8rem,3vw,2.4rem); font-weight: 800;
    letter-spacing: -0.5px; color: #0f172a; margin-bottom: 16px;
  }
  .rp-page .rp-section-sub {
    text-align: center !important; color: #64748b; font-size: 1.05rem; line-height: 1.8;
    max-width: 640px; margin: 0 auto 56px; display: block;
  }

  .rp-features-bg { background: linear-gradient(180deg,#f0f9ff 0%,#e0f2fe 100%); padding: 80px 60px; }
  .rp-features-inner { max-width: 1100px; margin: 0 auto; text-align: center; }
  .rp-features-grid {
    display: grid; grid-template-columns: repeat(3, 1fr); gap: 20px; margin-top: 0;
  }
  .rp-feature-card {
    background: rgba(255,255,255,0.7); backdrop-filter: blur(16px);
    border: 1px solid rgba(255,255,255,0.9); border-radius: 16px; padding: 28px 24px;
    box-shadow: 0 4px 20px rgba(0,0,0,0.06); transition: transform 0.2s, box-shadow 0.2s;
  }
  .rp-feature-card:hover { transform: translateY(-4px); box-shadow: 0 12px 32px rgba(37,99,235,0.1); }
  .rp-feature-icon { font-size: 1.8rem; margin-bottom: 14px; }
  .rp-feature-card h3 { font-size: 1rem; font-weight: 700; color: #0f172a; margin-bottom: 8px; }
  .rp-feature-card p { font-size: 0.88rem; color: #64748b; line-height: 1.6; }

  .rp-steps-grid { display: grid; grid-template-columns: repeat(3, 1fr); gap: 24px; }
  .rp-step {
    background: #ffffff; border: 1px solid rgba(37,99,235,0.1); border-radius: 16px;
    padding: 32px 28px; box-shadow: 0 4px 24px rgba(0,0,0,0.05);
    transition: transform 0.2s, box-shadow 0.2s;
  }
  .rp-step:hover { transform: translateY(-4px); box-shadow: 0 12px 32px rgba(37,99,235,0.12); }
  .rp-step-num {
    width: 44px; height: 44px; border-radius: 12px;
    background: linear-gradient(135deg,#2563eb,#06b6d4); color: #fff;
    font-size: 1.1rem; font-weight: 800;
    display: flex; align-items: center; justify-content: center;
    margin-bottom: 18px; box-shadow: 0 4px 12px rgba(37,99,235,0.3);
  }
  .rp-step h3 { font-size: 1.05rem; font-weight: 700; color: #0f172a; margin-bottom: 8px; }
  .rp-step p { font-size: 0.9rem; color: #64748b; line-height: 1.6; }

  .rp-cta {
    margin: 0 60px 80px; border-radius: 24px;
    background: linear-gradient(135deg,#2563eb 0%,#06b6d4 100%);
    padding: 64px 60px; text-align: center;
    box-shadow: 0 20px 60px rgba(37,99,235,0.25);
  }
  .rp-cta h2 { font-size: clamp(1.8rem,3vw,2.4rem); font-weight: 800; color: #fff; margin-bottom: 14px; letter-spacing: -0.5px; }
  .rp-cta p { color: rgba(255,255,255,0.8); font-size: 1.05rem; margin-bottom: 36px; }
  .rp-cta-btns { display: flex; gap: 14px; justify-content: center; flex-wrap: wrap; }
  .rp-btn-white { background: #fff; color: #2563eb; font-weight: 700; border: none; box-shadow: 0 4px 14px rgba(0,0,0,0.15); }
  .rp-btn-white:hover { opacity: 0.95; transform: translateY(-1px); }
  .rp-btn-ghost { background: rgba(255,255,255,0.15); color: #fff; border: 1.5px solid rgba(255,255,255,0.4); }
  .rp-btn-ghost:hover { background: rgba(255,255,255,0.25); }

  .rp-footer {
    border-top: 1px solid rgba(37,99,235,0.1); padding: 32px 60px;
    display: flex; align-items: center; justify-content: space-between; flex-wrap: wrap; gap: 12px;
  }
  .rp-footer-logo {
    font-size: 1.1rem; font-weight: 800;
    background: linear-gradient(90deg,#2563eb,#06b6d4);
    -webkit-background-clip: text; -webkit-text-fill-color: transparent;
  }
  .rp-footer p { font-size: 0.85rem; color: #94a3b8; }
</style>

<div class="rp-page">
""", unsafe_allow_html=True)

# Auth-aware nav
if "user_id" in st.session_state:
    nav_links = f"""
      <span style="font-size:0.85rem;color:#64748b;font-family:Inter,sans-serif;">{st.session_state.user_email}</span>
      <a href="/chat" target="_self" class="rp-btn rp-btn-outline">&#128172; Chat</a>
      <a href="/admin" target="_self" class="rp-btn rp-btn-fill">&#128274; Admin</a>
    """
else:
    nav_links = """
      <a href="/login" target="_self" class="rp-btn rp-btn-outline">&#128274; Login</a>
      <a href="/login" target="_self" class="rp-btn rp-btn-fill">&#10024; Get Started</a>
    """

st.markdown(f"""
<nav class="rp-nav">
  <div class="rp-logo">&#128221; AskMyDocs</div>
  <div class="rp-nav-links">{nav_links}</div>
</nav>
""", unsafe_allow_html=True)

st.markdown("""
  <section class="rp-hero">
    <div class="rp-hero-badge">&#10022; AI-Powered Document Intelligence</div>
    <h1>Chat with your PDFs.<br><span class="rp-grad-text">Powered by AI.</span></h1>
    <p>AskMyDocs lets you upload any PDF and have a natural conversation with it. Ask questions, get instant answers — grounded in your documents.</p>
    <div class="rp-hero-btns">
      <a href="/login" target="_self" class="rp-btn rp-btn-fill rp-btn-lg">&#128172; Start Chatting</a>
      <a href="/login" target="_self" class="rp-btn rp-btn-outline rp-btn-lg">&#10024; Get Started</a>
    </div>
  </section>

  <div class="rp-section">
    <div class="rp-section-label">What is AskMyDocs?</div>
    <div class="rp-section-title">Your documents, <span class="rp-grad-text">finally answerable</span></div>
    <p class="rp-section-sub">AskMyDocs is a Retrieval-Augmented Generation (RAG) application that turns static PDFs into an intelligent, conversational knowledge base. Upload once, ask forever — and get answers that actually make sense.</p>
  </div>

  <div class="rp-features-bg">
    <div class="rp-features-inner">
      <div class="rp-section-label">How It Works</div>
      <div class="rp-section-title">Three steps to <span class="rp-grad-text">instant answers</span></div>
      <p class="rp-section-sub">No setup, no complexity. Just upload, index, and ask.</p>
      <div class="rp-steps-grid">
        <div class="rp-step">
          <div class="rp-step-num">1</div>
          <h3>Upload Your PDFs</h3>
          <p>Head to the Admin panel and upload one or more PDF files. AskMyDocs accepts any text-based PDF document.</p>
        </div>
        <div class="rp-step">
          <div class="rp-step-num">2</div>
          <h3>AI Indexes and Understands</h3>
          <p>Your documents are split into smart chunks, embedded using HuggingFace models, and stored in a local ChromaDB vector store.</p>
        </div>
        <div class="rp-step">
          <div class="rp-step-num">3</div>
          <h3>Ask Anything</h3>
          <p>Open the Chat page and start asking. AskMyDocs finds the most relevant context and generates a clear, natural answer using Groq LLM.</p>
        </div>
      </div>
    </div>
  </div>

  <div style="padding: 80px 60px; background: #f0f9ff;">
    <div style="max-width: 1100px; margin: 0 auto;">
      <div class="rp-section-label">Features</div>
      <div class="rp-section-title">Everything you need, <span class="rp-grad-text">nothing you don&#39;t</span></div>
      <p class="rp-section-sub">Built lean and fast. AskMyDocs focuses on what matters — getting you answers from your documents.</p>
      <div class="rp-features-grid">
        <div class="rp-feature-card">
          <div class="rp-feature-icon">&#128194;</div>
          <h3>Multi-PDF Support</h3>
          <p>Upload and index multiple PDFs at once. All documents are searchable together in a unified knowledge base.</p>
        </div>
        <div class="rp-feature-card">
          <div class="rp-feature-icon">&#129504;</div>
          <h3>Smart Chunking</h3>
          <p>Documents are split with overlapping chunks for better context preservation, so no information falls through the cracks.</p>
        </div>
        <div class="rp-feature-card">
          <div class="rp-feature-icon">&#9889;</div>
          <h3>Groq LLM</h3>
          <p>Powered by Groq's blazing-fast inference with Llama 3 — responses are near-instant even for complex questions.</p>
        </div>
        <div class="rp-feature-card">
          <div class="rp-feature-icon">&#128269;</div>
          <h3>Semantic Search</h3>
          <p>Uses HuggingFace sentence embeddings to find semantically similar content, not just keyword matches.</p>
        </div>
        <div class="rp-feature-card">
          <div class="rp-feature-icon">&#128172;</div>
          <h3>General Chat</h3>
          <p>Not everything needs a PDF. AskMyDocs handles casual conversation, greetings, and general questions naturally.</p>
        </div>
        <div class="rp-feature-card">
          <div class="rp-feature-icon">&#128274;</div>
          <h3>Password-Protected Admin</h3>
          <p>Document management is secured behind a password gate — only admins can upload or reset the knowledge base.</p>
        </div>
      </div>
    </div>
  </div>

  <div class="rp-cta">
    <h2>Ready to talk to your documents?</h2>
    <p>Start chatting in seconds — no configuration required.</p>
    <div class="rp-cta-btns">
      <a href="/chat" target="_self" class="rp-btn rp-btn-white rp-btn-lg">&#128172; Open Chat</a>
      <a href="/admin" target="_self" class="rp-btn rp-btn-ghost rp-btn-lg">&#128274; Go to Admin</a>
    </div>
  </div>

  <footer class="rp-footer">
    <div class="rp-footer-logo">&#128221; AskMyDocs</div>
    <p>Built with Streamlit &middot; LangChain &middot; ChromaDB &middot; Groq</p>
    <p>&#169; 2026 AskMyDocs. All rights reserved.</p>
  </footer>

</div>
""", unsafe_allow_html=True)
