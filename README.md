# PDF RAG Chat App

A two-dashboard web app to chat with your PDF documents using AI.

## Setup Instructions

### 1. Prerequisites
- Python 3.9 or higher
- pip (comes with Python)

### 2. Install dependencies
```bash
pip install -r requirements.txt
```

### 3. Get your free Groq API key
1. Go to https://console.groq.com
2. Sign up → API Keys → Create API Key
3. Copy the key

### 4. Set up secrets
Edit `.streamlit/secrets.toml`:
```toml
GROQ_API_KEY = "paste_your_groq_key_here"
ADMIN_PASSWORD = "choose_a_strong_password"
```

### 5. Run the app
```bash
streamlit run app.py
```

The app will open at: http://localhost:8501

## Usage

- Go to **Admin** page → Enter password → Upload PDFs → Click "Process & Index"
- Go to **Chat** page → Ask questions

## Deploy to Streamlit Cloud (Free)

1. Push code to a GitHub repository (exclude `secrets.toml` — it's in `.gitignore`)
2. Go to https://share.streamlit.io
3. Connect your GitHub repo
4. In "Advanced settings" → add your secrets (same content as `secrets.toml`)
5. Deploy — you get a free public URL!

## Architecture

```
rag-app/
├── app.py                  # Main entry point — home page
├── pages/
│   ├── admin.py            # Admin dashboard (password protected)
│   └── chat.py             # Public chat dashboard
├── core/
│   ├── embedder.py         # PDF processing & embedding logic
│   ├── retriever.py        # ChromaDB query logic
│   └── llm.py              # Groq API integration
├── data/
│   ├── uploads/            # Temporarily stores uploaded PDFs
│   └── vectorstore/        # ChromaDB persistent storage
└── .streamlit/
    ├── secrets.toml        # API keys and admin password (never commit)
    └── config.toml         # UI theme and server settings
```

## Tech Stack

| Component | Library |
|---|---|
| Web UI | Streamlit |
| PDF Reading | PyMuPDF (fitz) |
| Text Chunking | LangChain RecursiveCharacterTextSplitter |
| Embeddings | sentence-transformers/all-MiniLM-L6-v2 (local, free) |
| Vector Store | ChromaDB (local) |
| LLM | Groq API — llama3-8b-8192 (free) |
