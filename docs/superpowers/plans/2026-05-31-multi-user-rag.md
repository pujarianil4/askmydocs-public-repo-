# Multi-User RAG Application Implementation Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Transform the single-user RAG app into a multi-user platform where each user has an isolated document store, their own chat history, and can generate a public share link that lets anyone chat with their uploaded PDFs.

**Architecture:** SQLite stores user accounts (email + PBKDF2 password hash + unique share token UUID). ChromaDB collections are namespaced per user (`user_{id}`), so uploads and queries are fully isolated. A public `/shared?token=<uuid>` page lets anyone chat with a specific user's documents without logging in.

**Tech Stack:** SQLite (stdlib `sqlite3`), `hashlib.pbkdf2_hmac` (stdlib), `uuid` (stdlib), Streamlit session state, ChromaDB per-collection, LangChain, Groq

---

## File Map

| Action | File | Responsibility |
|--------|------|----------------|
| Create | `core/database.py` | SQLite init, user CRUD, token lookup |
| Create | `core/auth.py` | Password hashing, register/login logic |
| Create | `core/auth_guard.py` | Session check, redirect, logout helper |
| Create | `pages/login.py` | Login + register UI |
| Create | `pages/shared.py` | Public read-only chat via share token |
| Create | `tests/test_database.py` | Tests for database layer |
| Create | `tests/test_auth.py` | Tests for auth logic |
| Modify | `core/embedder.py` | Accept `user_id` param; per-user collection |
| Modify | `core/retriever.py` | Accept `user_id` param; pass to embedder |
| Modify | `pages/admin.py` | Replace password gate with auth guard; add share link UI |
| Modify | `pages/chat.py` | Add auth guard; pass user_id to retriever |
| Modify | `app.py` | Auth-aware navbar (Login / Logout) |

---

## Task 1: Install pytest

**Files:**
- Modify: `requirements.txt`

- [ ] **Step 1: Add pytest**

  Append to `requirements.txt`:
  ```
  pytest
  ```

- [ ] **Step 2: Install**

  ```bash
  .venv/bin/pip install pytest
  ```

  Expected: `Successfully installed pytest-...`

- [ ] **Step 3: Commit**

  ```bash
  git add requirements.txt
  git commit -m "chore: add pytest for testing"
  ```

---

## Task 2: Database layer

**Files:**
- Create: `core/database.py`
- Create: `tests/__init__.py`
- Create: `tests/test_database.py`

- [ ] **Step 1: Write failing tests**

  Create `tests/__init__.py` (empty).

  Create `tests/test_database.py`:
  ```python
  import pytest
  from core import database


  @pytest.fixture(autouse=True)
  def temp_db(tmp_path, monkeypatch):
      monkeypatch.setattr(database, "DB_PATH", str(tmp_path / "test.db"))
      database.init_db()


  def test_create_and_get_user_by_email():
      user_id = database.create_user("a@b.com", "hashed", "tok-1")
      assert isinstance(user_id, int)
      user = database.get_user_by_email("a@b.com")
      assert user["email"] == "a@b.com"
      assert user["password_hash"] == "hashed"
      assert user["share_token"] == "tok-1"


  def test_get_user_by_token():
      database.create_user("x@y.com", "hashed", "my-token")
      user = database.get_user_by_token("my-token")
      assert user["email"] == "x@y.com"


  def test_get_user_not_found_returns_none():
      assert database.get_user_by_email("nobody@example.com") is None
      assert database.get_user_by_token("bad-token") is None


  def test_duplicate_email_raises():
      database.create_user("dup@example.com", "hash1", "tok1")
      with pytest.raises(Exception):
          database.create_user("dup@example.com", "hash2", "tok2")
  ```

- [ ] **Step 2: Run to verify tests fail**

  ```bash
  .venv/bin/pytest tests/test_database.py -v
  ```

  Expected: `ModuleNotFoundError: No module named 'core.database'`

- [ ] **Step 3: Implement `core/database.py`**

  ```python
  import os
  import sqlite3

  DB_PATH = "./data/users.db"


  def get_connection() -> sqlite3.Connection:
      os.makedirs("./data", exist_ok=True)
      conn = sqlite3.connect(DB_PATH)
      conn.row_factory = sqlite3.Row
      return conn


  def init_db() -> None:
      conn = get_connection()
      conn.execute("""
          CREATE TABLE IF NOT EXISTS users (
              id            INTEGER PRIMARY KEY AUTOINCREMENT,
              email         TEXT UNIQUE NOT NULL,
              password_hash TEXT NOT NULL,
              share_token   TEXT UNIQUE NOT NULL,
              created_at    TIMESTAMP DEFAULT CURRENT_TIMESTAMP
          )
      """)
      conn.commit()
      conn.close()


  def create_user(email: str, password_hash: str, share_token: str) -> int:
      conn = get_connection()
      cursor = conn.execute(
          "INSERT INTO users (email, password_hash, share_token) VALUES (?, ?, ?)",
          (email, password_hash, share_token),
      )
      user_id = cursor.lastrowid
      conn.commit()
      conn.close()
      return user_id


  def get_user_by_email(email: str) -> dict | None:
      conn = get_connection()
      row = conn.execute("SELECT * FROM users WHERE email = ?", (email,)).fetchone()
      conn.close()
      return dict(row) if row else None


  def get_user_by_token(token: str) -> dict | None:
      conn = get_connection()
      row = conn.execute(
          "SELECT * FROM users WHERE share_token = ?", (token,)
      ).fetchone()
      conn.close()
      return dict(row) if row else None
  ```

- [ ] **Step 4: Run tests to verify they pass**

  ```bash
  .venv/bin/pytest tests/test_database.py -v
  ```

  Expected: 4 tests PASSED

- [ ] **Step 5: Commit**

  ```bash
  git add core/database.py tests/__init__.py tests/test_database.py
  git commit -m "feat: add SQLite database layer for user accounts"
  ```

---

## Task 3: Auth logic

**Files:**
- Create: `core/auth.py`
- Create: `tests/test_auth.py`

- [ ] **Step 1: Write failing tests**

  Create `tests/test_auth.py`:
  ```python
  import pytest
  from core.auth import hash_password, verify_password, generate_share_token


  def test_hash_and_verify_correct_password():
      h = hash_password("mypassword")
      assert verify_password("mypassword", h)


  def test_wrong_password_fails_verification():
      h = hash_password("mypassword")
      assert not verify_password("wrongpassword", h)


  def test_same_password_produces_different_hashes():
      h1 = hash_password("same")
      h2 = hash_password("same")
      assert h1 != h2  # different random salts


  def test_share_tokens_are_unique():
      tokens = {generate_share_token() for _ in range(100)}
      assert len(tokens) == 100


  def test_verify_malformed_hash_returns_false():
      assert not verify_password("pw", "notahash")
      assert not verify_password("pw", "")


  @pytest.fixture
  def clean_db(tmp_path, monkeypatch):
      from core import database
      monkeypatch.setattr(database, "DB_PATH", str(tmp_path / "test.db"))
      database.init_db()


  def test_register_new_user(clean_db):
      from core.auth import register_user
      user = register_user("new@example.com", "password123")
      assert user["email"] == "new@example.com"
      assert "id" in user
      assert len(user["share_token"]) > 10


  def test_register_duplicate_email_raises(clean_db):
      from core.auth import register_user
      register_user("dup@example.com", "pass")
      with pytest.raises(ValueError, match="already registered"):
          register_user("dup@example.com", "pass2")


  def test_login_with_correct_credentials(clean_db):
      from core.auth import register_user, login_user
      register_user("login@example.com", "mypass")
      user = login_user("login@example.com", "mypass")
      assert user["email"] == "login@example.com"
      assert "share_token" in user


  def test_login_wrong_password_raises(clean_db):
      from core.auth import register_user, login_user
      register_user("x@example.com", "correct")
      with pytest.raises(ValueError, match="Invalid"):
          login_user("x@example.com", "wrong")


  def test_login_unknown_email_raises(clean_db):
      from core.auth import login_user
      with pytest.raises(ValueError, match="Invalid"):
          login_user("nobody@example.com", "pass")
  ```

- [ ] **Step 2: Run to verify tests fail**

  ```bash
  .venv/bin/pytest tests/test_auth.py -v
  ```

  Expected: `ModuleNotFoundError: No module named 'core.auth'`

- [ ] **Step 3: Implement `core/auth.py`**

  ```python
  import hashlib
  import hmac
  import os
  import uuid


  def hash_password(password: str) -> str:
      salt = os.urandom(32)
      key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
      return salt.hex() + ":" + key.hex()


  def verify_password(password: str, stored_hash: str) -> bool:
      try:
          salt_hex, key_hex = stored_hash.split(":", 1)
          salt = bytes.fromhex(salt_hex)
          key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
          return hmac.compare_digest(key.hex(), key_hex)
      except Exception:
          return False


  def generate_share_token() -> str:
      return str(uuid.uuid4())


  def register_user(email: str, password: str) -> dict:
      from core.database import create_user, get_user_by_email, init_db

      init_db()
      if get_user_by_email(email):
          raise ValueError("Email already registered.")

      password_hash = hash_password(password)
      share_token = generate_share_token()
      user_id = create_user(email, password_hash, share_token)
      return {"id": user_id, "email": email, "share_token": share_token}


  def login_user(email: str, password: str) -> dict:
      from core.database import get_user_by_email, init_db

      init_db()
      user = get_user_by_email(email)
      if not user or not verify_password(password, user["password_hash"]):
          raise ValueError("Invalid email or password.")

      return {
          "id": user["id"],
          "email": user["email"],
          "share_token": user["share_token"],
      }
  ```

- [ ] **Step 4: Run tests**

  ```bash
  .venv/bin/pytest tests/test_auth.py -v
  ```

  Expected: 10 tests PASSED

- [ ] **Step 5: Commit**

  ```bash
  git add core/auth.py tests/test_auth.py
  git commit -m "feat: add auth logic with PBKDF2 password hashing and share token generation"
  ```

---

## Task 4: Per-user vectorstore

**Files:**
- Modify: `core/embedder.py`

The current `get_vectorstore()` uses a global `COLLECTION_NAME`. Replace it with `get_vectorstore_for_user(user_id)` that creates a per-user ChromaDB collection named `user_{user_id}`. All downstream functions take `user_id: int`.

- [ ] **Step 1: Rewrite `core/embedder.py`**

  Replace the entire file with:
  ```python
  import os
  import fitz
  import streamlit as st
  from langchain_text_splitters import RecursiveCharacterTextSplitter
  from langchain_huggingface import HuggingFaceEmbeddings
  from langchain_chroma import Chroma
  from langchain_core.documents import Document

  VECTORSTORE_PATH = "./data/vectorstore"
  UPLOADS_PATH = "./data/uploads"
  EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


  @st.cache_resource
  def get_embeddings():
      return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


  @st.cache_resource
  def get_vectorstore_for_user(user_id: int) -> Chroma:
      os.makedirs(VECTORSTORE_PATH, exist_ok=True)
      return Chroma(
          collection_name=f"user_{user_id}",
          embedding_function=get_embeddings(),
          persist_directory=VECTORSTORE_PATH,
      )


  def extract_text_from_pdf(file_bytes: bytes, filename: str) -> list[dict]:
      doc = fitz.open(stream=file_bytes, filetype="pdf")
      pages = []
      has_text = False
      for page_num in range(len(doc)):
          page = doc[page_num]
          text = page.get_text()
          if text.strip():
              has_text = True
              pages.append({"text": text, "page": page_num + 1, "source": filename})
      doc.close()
      if not has_text:
          raise ValueError(
              f"'{filename}' appears to be a scanned PDF. Text extraction may be limited."
          )
      return pages


  def process_and_store_pdfs(uploaded_files, user_id: int) -> dict:
      os.makedirs(UPLOADS_PATH, exist_ok=True)
      os.makedirs(VECTORSTORE_PATH, exist_ok=True)

      splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
      vectorstore = get_vectorstore_for_user(user_id)

      total_chunks = 0
      warnings = []

      for uploaded_file in uploaded_files:
          file_bytes = uploaded_file.read()
          filename = uploaded_file.name

          try:
              pages = extract_text_from_pdf(file_bytes, filename)
          except ValueError as e:
              warnings.append(str(e))
              continue

          documents = []
          for page_data in pages:
              chunks = splitter.split_text(page_data["text"])
              for chunk in chunks:
                  documents.append(
                      Document(
                          page_content=chunk,
                          metadata={"source": page_data["source"], "page": page_data["page"]},
                      )
                  )

          vectorstore.add_documents(documents)
          total_chunks += len(documents)

      return {
          "num_files": len(uploaded_files) - len(warnings),
          "num_chunks": total_chunks,
          "warnings": warnings,
      }


  def get_indexed_documents(user_id: int) -> list[dict]:
      try:
          vectorstore = get_vectorstore_for_user(user_id)
          collection = vectorstore._collection
          results = collection.get(include=["metadatas"])
          doc_counts = {}
          for metadata in results["metadatas"]:
              source = metadata.get("source", "Unknown")
              doc_counts[source] = doc_counts.get(source, 0) + 1
          return [{"name": name, "chunks": count} for name, count in doc_counts.items()]
      except Exception:
          return []


  def delete_all_documents(user_id: int) -> None:
      vectorstore = get_vectorstore_for_user(user_id)
      collection = vectorstore._collection
      all_ids = collection.get()["ids"]
      if all_ids:
          collection.delete(ids=all_ids)
  ```

- [ ] **Step 2: Verify no import errors**

  ```bash
  .venv/bin/python -c "from core.embedder import get_vectorstore_for_user, process_and_store_pdfs, get_indexed_documents, delete_all_documents; print('OK')"
  ```

  Expected: `OK`

- [ ] **Step 3: Commit**

  ```bash
  git add core/embedder.py
  git commit -m "feat: namespace ChromaDB collections per user_id"
  ```

---

## Task 5: Per-user retriever

**Files:**
- Modify: `core/retriever.py`

- [ ] **Step 1: Update `core/retriever.py`**

  Replace the entire file with:
  ```python
  from core.embedder import get_vectorstore_for_user
  from core.llm import get_llm_response

  TOP_K = 4

  RAG_PROMPT_TEMPLATE = """You are a helpful and friendly assistant. You have access to information extracted from uploaded PDF documents.

  Use the context below to understand the facts, then answer the question in your own words — naturally and conversationally, like a knowledgeable third party would.

  Important rules:
  - Always refer to people mentioned in the documents in third person (e.g. "Anil is...", "He has..."). Never say "I am" or speak as if you are that person.
  - Do NOT copy-paste sentences from the context. Synthesize the information and respond clearly.
  - If the context is not relevant to the question, use your general knowledge to respond naturally.

  Context from documents:
  {context}

  Question: {question}

  Answer:"""

  GENERAL_PROMPT_TEMPLATE = """You are a helpful and friendly assistant. Answer the following naturally.

  Question: {question}

  Answer:"""


  def get_answer(question: str, user_id: int) -> dict:
      """
      Retrieve relevant chunks from the user's collection and generate an answer.
      Falls back to general LLM response if no documents are indexed.
      Returns: {"answer": str, "sources": [{"file": str, "page": int}]}
      """
      try:
          vectorstore = get_vectorstore_for_user(user_id)
          collection = vectorstore._collection
          count = collection.count()

          if count == 0:
              prompt = GENERAL_PROMPT_TEMPLATE.format(question=question)
              answer = get_llm_response(prompt)
              return {"answer": answer, "sources": []}

          results = vectorstore.similarity_search(question, k=TOP_K)

          if not results:
              prompt = GENERAL_PROMPT_TEMPLATE.format(question=question)
              answer = get_llm_response(prompt)
              return {"answer": answer, "sources": []}

          context_parts = []
          sources = []
          seen_sources = set()

          for doc in results:
              context_parts.append(doc.page_content)
              source_key = f"{doc.metadata.get('source', 'Unknown')}_{doc.metadata.get('page', 0)}"
              if source_key not in seen_sources:
                  sources.append({
                      "file": doc.metadata.get("source", "Unknown"),
                      "page": doc.metadata.get("page", 0),
                  })
                  seen_sources.add(source_key)

          context = "\n\n---\n\n".join(context_parts)
          prompt = RAG_PROMPT_TEMPLATE.format(context=context, question=question)
          answer = get_llm_response(prompt)
          return {"answer": answer, "sources": sources}

      except Exception as e:
          return {"answer": f"An error occurred: {str(e)}", "sources": []}
  ```

- [ ] **Step 2: Verify import**

  ```bash
  .venv/bin/python -c "from core.retriever import get_answer; print('OK')"
  ```

  Expected: `OK`

- [ ] **Step 3: Commit**

  ```bash
  git add core/retriever.py
  git commit -m "feat: pass user_id through retriever to per-user vectorstore"
  ```

---

## Task 6: Auth guard helper

**Files:**
- Create: `core/auth_guard.py`

- [ ] **Step 1: Create `core/auth_guard.py`**

  ```python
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
  ```

- [ ] **Step 2: Verify import**

  ```bash
  .venv/bin/python -c "from core.auth_guard import require_auth, get_current_user, set_session, logout; print('OK')"
  ```

  Expected: `OK`

- [ ] **Step 3: Commit**

  ```bash
  git add core/auth_guard.py
  git commit -m "feat: add auth guard helper for session management"
  ```

---

## Task 7: Login / Register page

**Files:**
- Create: `pages/login.py`

- [ ] **Step 1: Create `pages/login.py`**

  ```python
  import streamlit as st
  from core.auth import register_user, login_user
  from core.auth_guard import set_session

  st.set_page_config(page_title="Login — Rag Pipe", page_icon="🔐", layout="wide")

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
    <div class="rp-logo">&#9889; Rag Pipe</div>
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
  ```

- [ ] **Step 2: Verify page loads without errors**

  With the Streamlit app running, visit `http://localhost:8501/login`.

  Expected: Login/Register tabs visible, no Python tracebacks.

- [ ] **Step 3: Commit**

  ```bash
  git add pages/login.py
  git commit -m "feat: add login and register page"
  ```

---

## Task 8: Update admin page

**Files:**
- Modify: `pages/admin.py`

Replace the entire file. Key changes:
- Remove the single-password gate; use `require_auth()` instead.
- All embedder calls pass `user["id"]`.
- New "Share Your Chat" card at the top shows the user's public share URL.
- Navbar shows logged-in email and a Logout button.

- [ ] **Step 1: Replace `pages/admin.py`**

  ```python
  import streamlit as st
  from core.auth_guard import require_auth, get_current_user, logout
  from core.embedder import process_and_store_pdfs, get_indexed_documents, delete_all_documents
  from core.database import init_db

  st.set_page_config(page_title="Admin — Rag Pipe", page_icon="🔐", layout="wide")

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

  # Navbar
  st.markdown(f"""
  <nav class="rp-nav">
    <div class="rp-logo">&#9889; Rag Pipe</div>
    <div class="rp-nav-links">
      <span class="rp-nav-email">{user['email']}</span>
      <a href="/" target="_self" class="rp-btn rp-btn-outline">&#127968; Home</a>
      <a href="/chat" target="_self" class="rp-btn rp-btn-fill">&#128172; Chat</a>
    </div>
  </nav>
  """, unsafe_allow_html=True)

  # Logout button in a small column to keep it in the UI
  _, logout_col = st.columns([6, 1])
  with logout_col:
      if st.button("Logout", key="logout_btn"):
          logout()
          st.switch_page("pages/login.py")

  # Page header
  st.markdown("""
  <div class="rp-page-header">
    <h1>&#128274; Admin Dashboard</h1>
    <p>Manage your knowledge base — upload, index, and reset PDFs.</p>
  </div>
  """, unsafe_allow_html=True)

  st.markdown('<div class="rp-content">', unsafe_allow_html=True)

  # ── SHARE LINK SECTION ──
  share_url = f"http://localhost:8501/shared?token={user['share_token']}"
  st.markdown("""
  <div class="rp-share-card">
    <div class="rp-share-title">&#128279; Your Public Share Link</div>
    <div class="rp-share-sub">Anyone with this link can chat with your uploaded PDFs — read-only, no login required.</div>
  </div>
  """, unsafe_allow_html=True)
  st.text_input("Share URL", value=share_url, key="share_url_display", label_visibility="collapsed")

  # ── UPLOAD SECTION ──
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

  # ── INDEXED DOCUMENTS ──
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

  # ── DANGER ZONE ──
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
  ```

- [ ] **Step 2: Test admin page**

  Visit `http://localhost:8501/admin` while not logged in.
  Expected: Redirected to `/login`.

  Log in, then visit `/admin`.
  Expected: Dashboard with share link, upload, documents list.

- [ ] **Step 3: Commit**

  ```bash
  git add pages/admin.py
  git commit -m "feat: update admin to per-user auth and show share link"
  ```

---

## Task 9: Update chat page

**Files:**
- Modify: `pages/chat.py`

- [ ] **Step 1: Update `pages/chat.py`**

  Replace top of file (imports + auth check) and the `get_answer` call:

  Replace the entire file with:
  ```python
  import streamlit as st
  from core.retriever import get_answer
  from core.auth_guard import require_auth, get_current_user, logout
  from core.database import init_db

  st.set_page_config(page_title="Chat — Rag Pipe", page_icon="💬", layout="wide")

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
    <div class="rp-logo">&#9889; Rag Pipe</div>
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
  ```

- [ ] **Step 2: Test**

  Visit `http://localhost:8501/chat` without logging in.
  Expected: Redirect to `/login`.

  After login: chat works, answers are scoped to that user's PDFs.

- [ ] **Step 3: Commit**

  ```bash
  git add pages/chat.py
  git commit -m "feat: add auth guard and per-user context to chat page"
  ```

---

## Task 10: Update landing page

**Files:**
- Modify: `app.py`

Update the navbar so it shows Login/Register when not logged in, and the user's email + Logout when logged in. The rest of the landing page is unchanged.

- [ ] **Step 1: Replace the nav HTML in `app.py`**

  Find the current nav block in `app.py`:
  ```python
  st.markdown("""
  <nav class="rp-nav">
    <div class="rp-logo">&#9889; Rag Pipe</div>
    <div class="rp-nav-links">
      <a href="/chat" target="_self" class="rp-btn rp-btn-outline">&#128172; Chat</a>
      <a href="/admin" target="_self" class="rp-btn rp-btn-fill">&#128274; Admin</a>
    </div>
  </nav>
  """, unsafe_allow_html=True)
  ```

  Replace with:
  ```python
  from core.database import init_db
  init_db()

  if "user_id" in st.session_state:
      nav_links = f"""
        <span class="rp-nav-email" style="font-size:0.85rem;color:#64748b;font-family:Inter,sans-serif;">{st.session_state.user_email}</span>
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
    <div class="rp-logo">&#9889; Rag Pipe</div>
    <div class="rp-nav-links">{nav_links}</div>
  </nav>
  """, unsafe_allow_html=True)
  ```

  Also update the two CTA buttons in the hero section to point to `/login`:
  ```python
  # Find:
  <a href="/chat" target="_self" class="rp-btn rp-btn-fill rp-btn-lg">&#128172; Start Chatting</a>
  <a href="/admin" target="_self" class="rp-btn rp-btn-outline rp-btn-lg">&#128274; Admin Panel</a>

  # Replace with:
  <a href="/login" target="_self" class="rp-btn rp-btn-fill rp-btn-lg">&#128172; Start Chatting</a>
  <a href="/login" target="_self" class="rp-btn rp-btn-outline rp-btn-lg">&#10024; Get Started</a>
  ```

- [ ] **Step 2: Test**

  Visit `http://localhost:8501` not logged in → shows Login / Get Started buttons.
  Visit while logged in → shows email, Chat, Admin.

- [ ] **Step 3: Commit**

  ```bash
  git add app.py
  git commit -m "feat: auth-aware navbar on landing page"
  ```

---

## Task 11: Public shared chat page

**Files:**
- Create: `pages/shared.py`

The URL is `http://localhost:8501/shared?token=<uuid>`. The page reads the token from `st.query_params`, looks up the user, and renders a read-only chat using that user's collection. No login required.

- [ ] **Step 1: Create `pages/shared.py`**

  ```python
  import streamlit as st
  from core.retriever import get_answer
  from core.database import get_user_by_token, init_db

  st.set_page_config(page_title="Shared Chat — Rag Pipe", page_icon="🔗", layout="wide")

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
    <div class="rp-logo">&#9889; Rag Pipe</div>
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
  ```

- [ ] **Step 2: Test the share flow end-to-end**

  1. Register a new account at `http://localhost:8501/login`
  2. Go to Admin, upload a PDF, process it
  3. Copy the share URL shown in the "Your Public Share Link" box
  4. Open the share URL in a private/incognito window (no session)
  5. Ask a question → answer should come from the uploaded PDF

  Expected: Public user sees responses scoped to the owner's documents. No login prompt.

- [ ] **Step 3: Commit**

  ```bash
  git add pages/shared.py
  git commit -m "feat: public shared chat page via share token"
  ```

---

## Self-Review

**Spec coverage:**
- [x] User login and register — Task 7 (`pages/login.py`)
- [x] Per-user isolation — Tasks 4–5 (ChromaDB `user_{id}` collections)
- [x] Per-user admin (upload, index, delete) — Task 8 (`pages/admin.py`)
- [x] Per-user chat — Task 9 (`pages/chat.py`)
- [x] Public share link generation — Task 8 (share URL displayed in admin)
- [x] Public shared chat (read-only, no login) — Task 11 (`pages/shared.py`)
- [x] Auth guard (redirect to login if not authenticated) — Task 6 + used in Tasks 8–9
- [x] Logout — `logout()` in auth_guard, buttons in admin + chat

**Placeholder scan:** No TBDs, no "fill in later", all code blocks are complete.

**Type consistency:**
- `get_answer(question, user_id)` — defined Task 5, called Task 9 and 11 ✅
- `process_and_store_pdfs(files, user_id)` — defined Task 4, called Task 8 ✅
- `get_indexed_documents(user_id)` — defined Task 4, called Task 8 ✅
- `delete_all_documents(user_id)` — defined Task 4, called Task 8 ✅
- `set_session(user)` — defined Task 6, called Task 7 ✅
- `get_current_user()` returns `{id, email, share_token}` — used in Tasks 8–9 ✅

**Note on share URL:** The share URL is hardcoded to `http://localhost:8501`. In production (Streamlit Cloud, Docker, etc.) this base URL will differ. The token itself is always correct — only the host prefix needs updating.
