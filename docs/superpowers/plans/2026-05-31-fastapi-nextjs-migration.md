# FastAPI + Next.js Migration Plan

> **For agentic workers:** REQUIRED SUB-SKILL: Use superpowers:subagent-driven-development (recommended) or superpowers:executing-plans to implement this plan task-by-task. Steps use checkbox (`- [ ]`) syntax for tracking.

**Goal:** Migrate AskMyDocs from Streamlit to a FastAPI REST backend + Next.js frontend, preserving all existing functionality: multi-user auth, per-user RAG, and public share links.

**Architecture:** FastAPI serves a JSON API under `/api/*` with JWT bearer auth; Next.js App Router handles all UI with auth state in localStorage via React context; the existing Python `core/` modules are reused in `backend/core/` with Streamlit dependencies stripped out.

**Tech Stack:** FastAPI, Uvicorn, PyJWT, python-multipart, python-dotenv, pytest (backend) · Next.js 14 App Router, TypeScript, Tailwind CSS (frontend)

---

## Two Subsystems — Can Be Executed in Parallel

Once Task 4 (schemas) is done, backend (Tasks 5–11) and frontend (Tasks 12–19) are fully independent. The frontend mocks API responses until the backend is running.

---

## File Map

### Backend
| Action | File | Responsibility |
|--------|------|----------------|
| Create | `backend/requirements.txt` | Python deps |
| Create | `backend/.env.example` | Env var template |
| Create | `backend/core/__init__.py` | Empty |
| Create | `backend/core/database.py` | Copy from root — no changes needed |
| Create | `backend/core/auth.py` | Copy from root — no changes needed |
| Create | `backend/core/embedder.py` | Remove `@st.cache_resource` → `functools.lru_cache` |
| Create | `backend/core/retriever.py` | Copy from root — already no st deps |
| Create | `backend/core/llm.py` | `st.secrets` → `os.environ` |
| Create | `backend/models/__init__.py` | Empty |
| Create | `backend/models/schemas.py` | All Pydantic request/response models |
| Create | `backend/middleware/__init__.py` | Empty |
| Create | `backend/middleware/auth.py` | JWT encode/decode + FastAPI dependency |
| Create | `backend/routers/__init__.py` | Empty |
| Create | `backend/routers/auth.py` | POST /register, /login · GET /me |
| Create | `backend/routers/documents.py` | POST /upload · GET / · DELETE / |
| Create | `backend/routers/chat.py` | POST /chat |
| Create | `backend/routers/share.py` | GET /{token} · POST /{token}/chat |
| Create | `backend/main.py` | App factory, CORS, router wiring |
| Create | `backend/tests/__init__.py` | Empty |
| Create | `backend/tests/conftest.py` | TestClient + temp DB fixture |
| Create | `backend/tests/test_auth.py` | Register + login route tests |

### Frontend
| Action | File | Responsibility |
|--------|------|----------------|
| Create | `frontend/` | `npx create-next-app` scaffold |
| Create | `frontend/lib/api.ts` | Typed fetch wrappers for all endpoints |
| Create | `frontend/lib/auth.tsx` | AuthContext + useAuth hook + token storage |
| Create | `frontend/components/Navbar.tsx` | Auth-aware top nav |
| Create | `frontend/components/ChatWindow.tsx` | Message bubbles + input |
| Create | `frontend/components/DocumentList.tsx` | Indexed docs list |
| Create | `frontend/components/ShareLinkCard.tsx` | Share URL display |
| Create | `frontend/app/layout.tsx` | Root layout wrapping AuthProvider |
| Create | `frontend/app/page.tsx` | Public landing page |
| Create | `frontend/app/login/page.tsx` | Login + Register tabs |
| Create | `frontend/app/chat/page.tsx` | Protected chat |
| Create | `frontend/app/admin/page.tsx` | Protected admin |
| Create | `frontend/app/shared/page.tsx` | Public shared chat (`?token=`) |

---

## Task 1: Backend structure + dependencies

**Files:**
- Create: `backend/requirements.txt`
- Create: `backend/.env.example`
- Create: `backend/core/__init__.py`, `backend/models/__init__.py`, `backend/middleware/__init__.py`, `backend/routers/__init__.py`, `backend/tests/__init__.py`

- [ ] **Step 1: Create directory structure**

```bash
mkdir -p backend/{core,models,middleware,routers,tests,data}
touch backend/core/__init__.py backend/models/__init__.py backend/middleware/__init__.py backend/routers/__init__.py backend/tests/__init__.py
```

- [ ] **Step 2: Create `backend/requirements.txt`**

```
fastapi==0.115.0
uvicorn[standard]==0.30.6
python-multipart==0.0.9
PyJWT==2.9.0
python-dotenv==1.0.1
pydantic[email]==2.8.2
groq==0.9.0
pymupdf==1.24.9
langchain==0.3.0
langchain-groq==0.2.0
langchain-chroma==0.1.4
langchain-huggingface==0.1.0
chromadb==0.5.5
sentence-transformers==3.0.1
torch==2.4.1
transformers==4.44.2
pytest==8.3.2
httpx==0.27.2
```

- [ ] **Step 3: Create `backend/.env.example`**

```
GROQ_API_KEY=your_groq_api_key_here
JWT_SECRET=change-this-to-a-long-random-string-in-production
```

- [ ] **Step 4: Create `backend/.env` by copying `.env.example` and filling in real values**

```bash
cp backend/.env.example backend/.env
# Edit backend/.env and set your real GROQ_API_KEY
```

- [ ] **Step 5: Install dependencies**

```bash
cd backend && python3 -m venv .venv && .venv/bin/pip install -r requirements.txt
```

Expected: all packages install without error.

---

## Task 2: Copy and adapt core modules

**Files:**
- Create: `backend/core/database.py` (copy, no changes)
- Create: `backend/core/auth.py` (copy, no changes)
- Create: `backend/core/retriever.py` (copy, no changes)
- Create: `backend/core/embedder.py` (remove `@st.cache_resource`)
- Create: `backend/core/llm.py` (replace `st.secrets` with `os.environ`)

- [ ] **Step 1: Copy database.py and auth.py unchanged**

```bash
cp core/database.py backend/core/database.py
cp core/auth.py backend/core/auth.py
```

- [ ] **Step 2: Copy retriever.py unchanged**

```bash
cp core/retriever.py backend/core/retriever.py
```

- [ ] **Step 3: Create `backend/core/embedder.py`** (remove Streamlit cache)

```python
import os
import functools
import fitz
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

VECTORSTORE_PATH = "./data/vectorstore"
UPLOADS_PATH = "./data/uploads"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


@functools.lru_cache(maxsize=1)
def get_embeddings() -> HuggingFaceEmbeddings:
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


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


def process_and_store_pdfs(file_pairs: list[tuple[bytes, str]], user_id: int) -> dict:
    """
    file_pairs: list of (file_bytes, filename) tuples.
    Returns {num_files, num_chunks, warnings}.
    """
    os.makedirs(UPLOADS_PATH, exist_ok=True)
    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    vectorstore = get_vectorstore_for_user(user_id)

    total_chunks = 0
    warnings = []

    for file_bytes, filename in file_pairs:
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
        "num_files": len(file_pairs) - len(warnings),
        "num_chunks": total_chunks,
        "warnings": warnings,
    }


def get_indexed_documents(user_id: int) -> list[dict]:
    try:
        vectorstore = get_vectorstore_for_user(user_id)
        collection = vectorstore._collection
        results = collection.get(include=["metadatas"])
        doc_counts: dict[str, int] = {}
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

- [ ] **Step 4: Create `backend/core/llm.py`** (replace st.secrets)

```python
import os
from groq import Groq


def get_llm_response(prompt: str) -> str:
    try:
        api_key = os.environ.get("GROQ_API_KEY", "")
        if not api_key or api_key == "your_groq_api_key_here":
            raise Exception("GROQ_API_KEY not set. Check your .env file.")

        client = Groq(api_key=api_key)
        chat_completion = client.chat.completions.create(
            messages=[{"role": "user", "content": prompt}],
            model="llama-3.1-8b-instant",
            temperature=0.5,
            max_tokens=1024,
        )
        return chat_completion.choices[0].message.content

    except Exception as e:
        error_msg = str(e)
        if "rate_limit" in error_msg.lower() or "429" in error_msg:
            raise Exception("Too many requests. Please wait a moment and try again.")
        raise Exception(f"LLM Error: {error_msg}")
```

- [ ] **Step 5: Verify all imports resolve**

```bash
cd backend && .venv/bin/python -c "
from core.database import init_db, create_user, get_user_by_email, get_user_by_token
from core.auth import register_user, login_user, hash_password, verify_password
from core.llm import get_llm_response
print('OK')
"
```

Expected: `OK`

---

## Task 3: Pydantic schemas

**Files:**
- Create: `backend/models/schemas.py`

- [ ] **Step 1: Create `backend/models/schemas.py`**

```python
from pydantic import BaseModel


class RegisterRequest(BaseModel):
    email: str
    password: str


class LoginRequest(BaseModel):
    email: str
    password: str


class UserInfo(BaseModel):
    id: int
    email: str
    share_token: str


class TokenResponse(BaseModel):
    access_token: str
    token_type: str = "bearer"
    user: UserInfo


class ChatRequest(BaseModel):
    question: str


class SourceInfo(BaseModel):
    file: str
    page: int


class ChatResponse(BaseModel):
    answer: str
    sources: list[SourceInfo]


class DocumentInfo(BaseModel):
    name: str
    chunks: int


class UploadResponse(BaseModel):
    num_files: int
    num_chunks: int
    warnings: list[str]


class ShareOwnerResponse(BaseModel):
    owner_email: str


class MessageResponse(BaseModel):
    message: str
```

- [ ] **Step 2: Verify**

```bash
cd backend && .venv/bin/python -c "from models.schemas import TokenResponse, ChatResponse, UploadResponse; print('OK')"
```

Expected: `OK`

---

## Task 4: JWT middleware

**Files:**
- Create: `backend/middleware/auth.py`

- [ ] **Step 1: Create `backend/middleware/auth.py`**

```python
import os
from datetime import datetime, timedelta, timezone

import jwt
from fastapi import Depends, HTTPException
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer

SECRET_KEY = os.environ.get("JWT_SECRET", "dev-secret-change-in-production")
ALGORITHM = "HS256"
EXPIRE_DAYS = 7

security = HTTPBearer()


def create_access_token(user_id: int) -> str:
    payload = {
        "sub": str(user_id),
        "exp": datetime.now(timezone.utc) + timedelta(days=EXPIRE_DAYS),
    }
    return jwt.encode(payload, SECRET_KEY, algorithm=ALGORITHM)


def decode_access_token(token: str) -> int:
    payload = jwt.decode(token, SECRET_KEY, algorithms=[ALGORITHM])
    return int(payload["sub"])


def get_current_user_id(
    credentials: HTTPAuthorizationCredentials = Depends(security),
) -> int:
    try:
        return decode_access_token(credentials.credentials)
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=401, detail="Token expired")
    except jwt.InvalidTokenError:
        raise HTTPException(status_code=401, detail="Invalid token")
```

- [ ] **Step 2: Verify**

```bash
cd backend && .venv/bin/python -c "
from middleware.auth import create_access_token, decode_access_token
token = create_access_token(42)
assert decode_access_token(token) == 42
print('OK')
"
```

Expected: `OK`

---

## Task 5: Auth router

**Files:**
- Create: `backend/routers/auth.py`

- [ ] **Step 1: Create `backend/routers/auth.py`**

```python
from fastapi import APIRouter, Depends, HTTPException

from core.auth import login_user, register_user
from core.database import get_user_by_email, init_db
from middleware.auth import create_access_token, get_current_user_id
from models.schemas import LoginRequest, RegisterRequest, TokenResponse, UserInfo

router = APIRouter(prefix="/api/auth", tags=["auth"])


def _build_token_response(user: dict) -> TokenResponse:
    return TokenResponse(
        access_token=create_access_token(user["id"]),
        user=UserInfo(id=user["id"], email=user["email"], share_token=user["share_token"]),
    )


@router.post("/register", response_model=TokenResponse)
def register(body: RegisterRequest):
    init_db()
    try:
        user = register_user(body.email, body.password)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return _build_token_response(user)


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest):
    init_db()
    try:
        user = login_user(body.email, body.password)
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    return _build_token_response(user)


@router.get("/me", response_model=UserInfo)
def me(user_id: int = Depends(get_current_user_id)):
    init_db()
    user = get_user_by_email.__module__  # unused — fetch by id instead
    from core.database import get_connection
    conn = get_connection()
    try:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    finally:
        conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="User not found")
    row = dict(row)
    return UserInfo(id=row["id"], email=row["email"], share_token=row["share_token"])
```

Wait — `get_user_by_email.__module__` is wrong. Let me fix the `me` endpoint properly.

- [ ] **Step 1 (corrected): Create `backend/routers/auth.py`**

```python
from fastapi import APIRouter, Depends, HTTPException

from core.auth import login_user, register_user
from core.database import get_connection, init_db
from middleware.auth import create_access_token, get_current_user_id
from models.schemas import LoginRequest, RegisterRequest, TokenResponse, UserInfo

router = APIRouter(prefix="/api/auth", tags=["auth"])


def _build_token_response(user: dict) -> TokenResponse:
    return TokenResponse(
        access_token=create_access_token(user["id"]),
        user=UserInfo(id=user["id"], email=user["email"], share_token=user["share_token"]),
    )


@router.post("/register", response_model=TokenResponse)
def register(body: RegisterRequest):
    init_db()
    try:
        user = register_user(body.email, body.password)
    except ValueError as e:
        raise HTTPException(status_code=400, detail=str(e))
    return _build_token_response(user)


@router.post("/login", response_model=TokenResponse)
def login(body: LoginRequest):
    init_db()
    try:
        user = login_user(body.email, body.password)
    except ValueError as e:
        raise HTTPException(status_code=401, detail=str(e))
    return _build_token_response(user)


@router.get("/me", response_model=UserInfo)
def me(user_id: int = Depends(get_current_user_id)):
    init_db()
    conn = get_connection()
    try:
        row = conn.execute("SELECT * FROM users WHERE id = ?", (user_id,)).fetchone()
    finally:
        conn.close()
    if not row:
        raise HTTPException(status_code=404, detail="User not found")
    row = dict(row)
    return UserInfo(id=row["id"], email=row["email"], share_token=row["share_token"])
```

- [ ] **Step 2: Verify import**

```bash
cd backend && .venv/bin/python -c "from routers.auth import router; print('OK')"
```

Expected: `OK`

---

## Task 6: Documents router

**Files:**
- Create: `backend/routers/documents.py`

- [ ] **Step 1: Create `backend/routers/documents.py`**

```python
from fastapi import APIRouter, Depends, HTTPException, UploadFile

from core.embedder import delete_all_documents, get_indexed_documents, process_and_store_pdfs
from middleware.auth import get_current_user_id
from models.schemas import DocumentInfo, MessageResponse, UploadResponse

router = APIRouter(prefix="/api/documents", tags=["documents"])


@router.post("/upload", response_model=UploadResponse)
async def upload_pdfs(
    files: list[UploadFile],
    user_id: int = Depends(get_current_user_id),
):
    if not files:
        raise HTTPException(status_code=400, detail="No files provided")

    file_pairs = []
    for f in files:
        if not f.filename or not f.filename.endswith(".pdf"):
            raise HTTPException(status_code=400, detail=f"{f.filename} is not a PDF")
        content = await f.read()
        file_pairs.append((content, f.filename))

    result = process_and_store_pdfs(file_pairs, user_id)
    return UploadResponse(**result)


@router.get("/", response_model=list[DocumentInfo])
def list_documents(user_id: int = Depends(get_current_user_id)):
    docs = get_indexed_documents(user_id)
    return [DocumentInfo(**d) for d in docs]


@router.delete("/", response_model=MessageResponse)
def delete_documents(user_id: int = Depends(get_current_user_id)):
    delete_all_documents(user_id)
    return MessageResponse(message="Knowledge base cleared")
```

- [ ] **Step 2: Verify import**

```bash
cd backend && .venv/bin/python -c "from routers.documents import router; print('OK')"
```

Expected: `OK`

---

## Task 7: Chat router

**Files:**
- Create: `backend/routers/chat.py`

- [ ] **Step 1: Create `backend/routers/chat.py`**

```python
from fastapi import APIRouter, Depends

from core.retriever import get_answer
from middleware.auth import get_current_user_id
from models.schemas import ChatRequest, ChatResponse, SourceInfo

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
def chat(body: ChatRequest, user_id: int = Depends(get_current_user_id)):
    result = get_answer(body.question, user_id)
    sources = [SourceInfo(file=s["file"], page=s["page"]) for s in result["sources"]]
    return ChatResponse(answer=result["answer"], sources=sources)
```

- [ ] **Step 2: Verify import**

```bash
cd backend && .venv/bin/python -c "from routers.chat import router; print('OK')"
```

Expected: `OK`

---

## Task 8: Share router

**Files:**
- Create: `backend/routers/share.py`

- [ ] **Step 1: Create `backend/routers/share.py`**

```python
from fastapi import APIRouter, HTTPException

from core.database import get_user_by_token, init_db
from core.retriever import get_answer
from models.schemas import ChatRequest, ChatResponse, ShareOwnerResponse, SourceInfo

router = APIRouter(prefix="/api/share", tags=["share"])


def _get_owner_or_404(token: str) -> dict:
    init_db()
    owner = get_user_by_token(token)
    if not owner:
        raise HTTPException(status_code=404, detail="Share link not found")
    return owner


@router.get("/{token}", response_model=ShareOwnerResponse)
def get_share_info(token: str):
    owner = _get_owner_or_404(token)
    return ShareOwnerResponse(owner_email=owner["email"])


@router.post("/{token}/chat", response_model=ChatResponse)
def shared_chat(token: str, body: ChatRequest):
    owner = _get_owner_or_404(token)
    result = get_answer(body.question, owner["id"])
    sources = [SourceInfo(file=s["file"], page=s["page"]) for s in result["sources"]]
    return ChatResponse(answer=result["answer"], sources=sources)
```

- [ ] **Step 2: Verify import**

```bash
cd backend && .venv/bin/python -c "from routers.share import router; print('OK')"
```

Expected: `OK`

---

## Task 9: Main FastAPI app

**Files:**
- Create: `backend/main.py`

- [ ] **Step 1: Create `backend/main.py`**

```python
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

load_dotenv()

from routers import auth, chat, documents, share

app = FastAPI(title="AskMyDocs API", version="1.0.0")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["http://localhost:3000"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

app.include_router(auth.router)
app.include_router(documents.router)
app.include_router(chat.router)
app.include_router(share.router)


@app.get("/api/health")
def health():
    return {"status": "ok"}
```

- [ ] **Step 2: Start the server and verify health check**

```bash
cd backend && .venv/bin/uvicorn main:app --reload --port 8000
```

In a separate terminal:
```bash
curl http://localhost:8000/api/health
```

Expected: `{"status":"ok"}`

Also open `http://localhost:8000/docs` — you should see all routes in the Swagger UI.

---

## Task 10: Backend tests

**Files:**
- Create: `backend/tests/conftest.py`
- Create: `backend/tests/test_auth.py`

- [ ] **Step 1: Create `backend/tests/conftest.py`**

```python
import os
import pytest
from fastapi.testclient import TestClient

os.environ["JWT_SECRET"] = "test-secret"
os.environ["GROQ_API_KEY"] = "test-key"


@pytest.fixture
def db_path(tmp_path, monkeypatch):
    import core.database as db_module
    monkeypatch.setattr(db_module, "DB_PATH", str(tmp_path / "test.db"))
    db_module.init_db()
    return tmp_path


@pytest.fixture
def client(db_path):
    from main import app
    with TestClient(app) as c:
        yield c
```

- [ ] **Step 2: Write failing tests in `backend/tests/test_auth.py`**

```python
def test_register_returns_token(client):
    res = client.post("/api/auth/register", json={"email": "a@b.com", "password": "password123"})
    assert res.status_code == 200
    data = res.json()
    assert "access_token" in data
    assert data["user"]["email"] == "a@b.com"
    assert "share_token" in data["user"]


def test_register_duplicate_returns_400(client):
    client.post("/api/auth/register", json={"email": "dup@b.com", "password": "password123"})
    res = client.post("/api/auth/register", json={"email": "dup@b.com", "password": "password123"})
    assert res.status_code == 400


def test_login_correct_credentials(client):
    client.post("/api/auth/register", json={"email": "x@b.com", "password": "password123"})
    res = client.post("/api/auth/login", json={"email": "x@b.com", "password": "password123"})
    assert res.status_code == 200
    assert "access_token" in res.json()


def test_login_wrong_password_returns_401(client):
    client.post("/api/auth/register", json={"email": "y@b.com", "password": "password123"})
    res = client.post("/api/auth/login", json={"email": "y@b.com", "password": "wrongpass"})
    assert res.status_code == 401


def test_me_returns_user(client):
    reg = client.post("/api/auth/register", json={"email": "me@b.com", "password": "password123"})
    token = reg.json()["access_token"]
    res = client.get("/api/auth/me", headers={"Authorization": f"Bearer {token}"})
    assert res.status_code == 200
    assert res.json()["email"] == "me@b.com"


def test_me_without_token_returns_403(client):
    res = client.get("/api/auth/me")
    assert res.status_code in (401, 403)
```

- [ ] **Step 3: Run tests**

```bash
cd backend && .venv/bin/pytest tests/test_auth.py -v
```

Expected: 6 tests PASSED

---

## Task 11: Next.js project setup

**Files:**
- Create: `frontend/` (via create-next-app)

- [ ] **Step 1: Verify Node.js is installed**

```bash
node --version && npm --version
```

Expected: Node 18+ and npm 9+

- [ ] **Step 2: Scaffold Next.js project**

```bash
cd /Users/anilpujari/Desktop/Work/zoniqx/testrepo/rag-app
npx create-next-app@14 frontend --typescript --tailwind --eslint --app --no-src-dir --import-alias "@/*"
```

When prompted for each option, accept all defaults.

- [ ] **Step 3: Verify it runs**

```bash
cd frontend && npm run dev
```

Open `http://localhost:3000` — should see Next.js default page.

- [ ] **Step 4: Create `frontend/.env.local`**

```
NEXT_PUBLIC_API_URL=http://localhost:8000
```

- [ ] **Step 5: Clean up default files**

Delete `frontend/app/page.tsx` content (we'll replace it in Task 15).
Delete `frontend/public/next.svg` and `frontend/public/vercel.svg`.

---

## Task 12: API client

**Files:**
- Create: `frontend/lib/api.ts`

- [ ] **Step 1: Create `frontend/lib/api.ts`**

```typescript
const API_BASE = process.env.NEXT_PUBLIC_API_URL ?? "http://localhost:8000";

function getToken(): string | null {
  if (typeof window === "undefined") return null;
  return localStorage.getItem("access_token");
}

async function apiFetch<T>(path: string, options: RequestInit = {}): Promise<T> {
  const token = getToken();
  const headers: Record<string, string> = {
    ...(options.headers as Record<string, string>),
  };
  if (token) headers["Authorization"] = `Bearer ${token}`;
  if (!(options.body instanceof FormData)) {
    headers["Content-Type"] = "application/json";
  }

  const res = await fetch(`${API_BASE}${path}`, { ...options, headers });
  if (!res.ok) {
    const err = await res.json().catch(() => ({ detail: "Request failed" }));
    throw new Error(err.detail ?? "Request failed");
  }
  return res.json() as Promise<T>;
}

// ── Auth ──────────────────────────────────────────────────────────────────

export interface User {
  id: number;
  email: string;
  share_token: string;
}

export interface TokenResponse {
  access_token: string;
  token_type: string;
  user: User;
}

export const authApi = {
  register: (email: string, password: string) =>
    apiFetch<TokenResponse>("/api/auth/register", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  login: (email: string, password: string) =>
    apiFetch<TokenResponse>("/api/auth/login", {
      method: "POST",
      body: JSON.stringify({ email, password }),
    }),

  me: () => apiFetch<User>("/api/auth/me"),
};

// ── Documents ─────────────────────────────────────────────────────────────

export interface DocumentInfo {
  name: string;
  chunks: number;
}

export interface UploadResponse {
  num_files: number;
  num_chunks: number;
  warnings: string[];
}

export const documentsApi = {
  upload: (files: File[]) => {
    const form = new FormData();
    files.forEach((f) => form.append("files", f));
    return apiFetch<UploadResponse>("/api/documents/upload", {
      method: "POST",
      body: form,
    });
  },

  list: () => apiFetch<DocumentInfo[]>("/api/documents/"),

  deleteAll: () =>
    apiFetch<{ message: string }>("/api/documents/", { method: "DELETE" }),
};

// ── Chat ──────────────────────────────────────────────────────────────────

export interface Source {
  file: string;
  page: number;
}

export interface ChatResponse {
  answer: string;
  sources: Source[];
}

export const chatApi = {
  send: (question: string) =>
    apiFetch<ChatResponse>("/api/chat/", {
      method: "POST",
      body: JSON.stringify({ question }),
    }),
};

// ── Share ─────────────────────────────────────────────────────────────────

export const shareApi = {
  getInfo: (token: string) =>
    apiFetch<{ owner_email: string }>(`/api/share/${token}`),

  chat: (token: string, question: string) =>
    apiFetch<ChatResponse>(`/api/share/${token}/chat`, {
      method: "POST",
      body: JSON.stringify({ question }),
    }),
};
```

---

## Task 13: Auth context

**Files:**
- Create: `frontend/lib/auth.tsx`

- [ ] **Step 1: Create `frontend/lib/auth.tsx`**

```typescript
"use client";

import {
  createContext,
  useCallback,
  useContext,
  useEffect,
  useState,
} from "react";
import { authApi, type User } from "./api";

interface AuthContextType {
  user: User | null;
  isLoading: boolean;
  login: (token: string, user: User) => void;
  logout: () => void;
}

const AuthContext = createContext<AuthContextType | null>(null);

export function AuthProvider({ children }: { children: React.ReactNode }) {
  const [user, setUser] = useState<User | null>(null);
  const [isLoading, setIsLoading] = useState(true);

  useEffect(() => {
    const token = localStorage.getItem("access_token");
    if (!token) {
      setIsLoading(false);
      return;
    }
    authApi
      .me()
      .then(setUser)
      .catch(() => localStorage.removeItem("access_token"))
      .finally(() => setIsLoading(false));
  }, []);

  const login = useCallback((token: string, userData: User) => {
    localStorage.setItem("access_token", token);
    setUser(userData);
  }, []);

  const logout = useCallback(() => {
    localStorage.removeItem("access_token");
    setUser(null);
  }, []);

  return (
    <AuthContext.Provider value={{ user, isLoading, login, logout }}>
      {children}
    </AuthContext.Provider>
  );
}

export function useAuth(): AuthContextType {
  const ctx = useContext(AuthContext);
  if (!ctx) throw new Error("useAuth must be used inside AuthProvider");
  return ctx;
}
```

---

## Task 14: Layout + Navbar

**Files:**
- Modify: `frontend/app/layout.tsx`
- Create: `frontend/components/Navbar.tsx`

- [ ] **Step 1: Create `frontend/components/Navbar.tsx`**

```typescript
"use client";

import Link from "next/link";
import { useRouter } from "next/navigation";
import { useAuth } from "@/lib/auth";

export default function Navbar() {
  const { user, logout } = useAuth();
  const router = useRouter();

  function handleLogout() {
    logout();
    router.push("/");
  }

  return (
    <nav className="sticky top-0 z-50 flex items-center justify-between px-16 py-4 bg-white/85 backdrop-blur-md border-b border-cyan-100">
      <Link href="/" className="text-2xl font-black bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
        📝 AskMyDocs
      </Link>

      <div className="flex items-center gap-3">
        {user ? (
          <>
            <span className="text-sm text-slate-500">{user.email}</span>
            <Link href="/chat" className="px-5 py-2 rounded-lg border border-blue-600 text-blue-600 text-sm font-semibold hover:bg-blue-50 transition">
              💬 Chat
            </Link>
            <Link href="/admin" className="px-5 py-2 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-400 text-white text-sm font-semibold shadow-md hover:opacity-90 transition">
              🔐 Admin
            </Link>
            <button
              onClick={handleLogout}
              className="px-5 py-2 rounded-lg border border-slate-200 text-sm font-semibold text-slate-600 hover:bg-slate-50 transition"
            >
              Logout
            </button>
          </>
        ) : (
          <>
            <Link href="/login" className="px-5 py-2 rounded-lg border border-blue-600 text-blue-600 text-sm font-semibold hover:bg-blue-50 transition">
              Login
            </Link>
            <Link href="/login" className="px-5 py-2 rounded-lg bg-gradient-to-r from-blue-600 to-cyan-400 text-white text-sm font-semibold shadow-md hover:opacity-90 transition">
              ✨ Get Started
            </Link>
          </>
        )}
      </div>
    </nav>
  );
}
```

- [ ] **Step 2: Update `frontend/app/layout.tsx`**

```typescript
import type { Metadata } from "next";
import { Inter } from "next/font/google";
import "./globals.css";
import { AuthProvider } from "@/lib/auth";
import Navbar from "@/components/Navbar";

const inter = Inter({ subsets: ["latin"] });

export const metadata: Metadata = {
  title: "AskMyDocs",
  description: "Chat with your PDF documents",
};

export default function RootLayout({
  children,
}: {
  children: React.ReactNode;
}) {
  return (
    <html lang="en">
      <body className={`${inter.className} bg-sky-50 min-h-screen`}>
        <AuthProvider>
          <Navbar />
          {children}
        </AuthProvider>
      </body>
    </html>
  );
}
```

---

## Task 15: Landing page

**Files:**
- Modify: `frontend/app/page.tsx`

- [ ] **Step 1: Replace `frontend/app/page.tsx`**

```typescript
import Link from "next/link";

export default function Home() {
  return (
    <main>
      {/* Hero */}
      <section className="text-center px-16 py-28 relative overflow-hidden">
        <div className="absolute inset-0 -z-10 bg-[radial-gradient(ellipse_at_50%_0%,rgba(37,99,235,0.08),transparent_70%)]" />
        <span className="inline-block px-4 py-1.5 rounded-full text-xs font-bold uppercase tracking-widest text-blue-600 bg-blue-50 border border-blue-100 mb-6">
          ✦ AI-Powered Document Intelligence
        </span>
        <h1 className="text-6xl font-black tracking-tight text-slate-900 mb-5 leading-tight">
          Chat with your PDFs.<br />
          <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
            Powered by AI.
          </span>
        </h1>
        <p className="text-xl text-slate-500 max-w-xl mx-auto mb-10 leading-relaxed">
          Upload any PDF and have a natural conversation with it. Ask questions, get instant answers — grounded in your documents.
        </p>
        <div className="flex gap-4 justify-center flex-wrap">
          <Link href="/login" className="px-8 py-4 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold text-lg shadow-lg hover:opacity-90 transition">
            💬 Start Chatting
          </Link>
          <Link href="/login" className="px-8 py-4 rounded-xl border-2 border-blue-600 text-blue-600 font-bold text-lg hover:bg-blue-50 transition">
            ✨ Get Started
          </Link>
        </div>
      </section>

      {/* How it works */}
      <section className="bg-gradient-to-b from-sky-50 to-sky-100 px-16 py-20">
        <p className="text-center text-xs font-bold uppercase tracking-widest text-cyan-500 mb-3">How It Works</p>
        <h2 className="text-center text-4xl font-black text-slate-900 mb-3">
          Three steps to{" "}
          <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
            instant answers
          </span>
        </h2>
        <p className="text-center text-slate-500 mb-14 max-w-lg mx-auto">No setup, no complexity. Just upload, index, and ask.</p>
        <div className="grid grid-cols-1 md:grid-cols-3 gap-6 max-w-5xl mx-auto">
          {[
            { n: "1", title: "Upload Your PDFs", body: "Go to your Admin panel and upload one or more PDF files. Any text-based PDF works." },
            { n: "2", title: "AI Indexes & Understands", body: "Documents are chunked, embedded with HuggingFace models, and stored in a local vector store." },
            { n: "3", title: "Ask Anything", body: "Open Chat and start asking. AskMyDocs finds the most relevant context and answers naturally." },
          ].map((s) => (
            <div key={s.n} className="bg-white rounded-2xl p-8 shadow-sm border border-blue-50 hover:-translate-y-1 transition">
              <div className="w-11 h-11 rounded-xl bg-gradient-to-br from-blue-600 to-cyan-400 text-white font-black text-lg flex items-center justify-center mb-5 shadow">
                {s.n}
              </div>
              <h3 className="font-bold text-slate-900 mb-2">{s.title}</h3>
              <p className="text-sm text-slate-500 leading-relaxed">{s.body}</p>
            </div>
          ))}
        </div>
      </section>

      {/* CTA */}
      <section className="mx-16 my-20 rounded-3xl bg-gradient-to-r from-blue-600 to-cyan-400 px-16 py-20 text-center shadow-2xl">
        <h2 className="text-4xl font-black text-white mb-4">Ready to talk to your documents?</h2>
        <p className="text-white/80 text-lg mb-10">Start chatting in seconds — no configuration required.</p>
        <div className="flex gap-4 justify-center flex-wrap">
          <Link href="/login" className="px-8 py-4 rounded-xl bg-white text-blue-600 font-bold text-lg shadow-lg hover:opacity-95 transition">
            💬 Open Chat
          </Link>
          <Link href="/login" className="px-8 py-4 rounded-xl border-2 border-white/50 text-white font-bold text-lg hover:bg-white/10 transition">
            🔐 Go to Admin
          </Link>
        </div>
      </section>

      {/* Footer */}
      <footer className="border-t border-blue-100 px-16 py-8 flex items-center justify-between flex-wrap gap-4">
        <span className="text-lg font-black bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">
          📝 AskMyDocs
        </span>
        <p className="text-sm text-slate-400">Built with FastAPI · Next.js · ChromaDB · Groq</p>
        <p className="text-sm text-slate-400">© 2026 AskMyDocs. All rights reserved.</p>
      </footer>
    </main>
  );
}
```

---

## Task 16: Login / Register page

**Files:**
- Create: `frontend/app/login/page.tsx`

- [ ] **Step 1: Create `frontend/app/login/page.tsx`**

```typescript
"use client";

import { useState } from "react";
import { useRouter } from "next/navigation";
import { authApi } from "@/lib/api";
import { useAuth } from "@/lib/auth";

type Tab = "login" | "register";

export default function LoginPage() {
  const [tab, setTab] = useState<Tab>("login");
  const [email, setEmail] = useState("");
  const [password, setPassword] = useState("");
  const [confirm, setConfirm] = useState("");
  const [error, setError] = useState("");
  const [loading, setLoading] = useState(false);
  const { login, user } = useAuth();
  const router = useRouter();

  if (user) {
    router.replace("/chat");
    return null;
  }

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    setError("");
    if (tab === "register") {
      if (password.length < 8) return setError("Password must be at least 8 characters.");
      if (password !== confirm) return setError("Passwords do not match.");
    }
    setLoading(true);
    try {
      const res = tab === "login"
        ? await authApi.login(email, password)
        : await authApi.register(email, password);
      login(res.access_token, res.user);
      router.push("/chat");
    } catch (err: unknown) {
      setError(err instanceof Error ? err.message : "Something went wrong");
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex items-center justify-center min-h-[calc(100vh-72px)] px-4">
      <div className="w-full max-w-md">
        {/* Card header */}
        <div className="bg-white rounded-2xl shadow-xl border border-blue-50 p-10">
          <div className="w-14 h-14 rounded-2xl bg-gradient-to-br from-blue-600 to-cyan-400 flex items-center justify-center text-2xl mx-auto mb-5 shadow-lg">
            {tab === "login" ? "🔐" : "✨"}
          </div>
          <h2 className="text-2xl font-black text-slate-900 text-center mb-1">
            {tab === "login" ? "Welcome back" : "Create account"}
          </h2>
          <p className="text-sm text-slate-500 text-center mb-6">
            {tab === "login" ? "Sign in to access your documents." : "Upload PDFs and start chatting instantly."}
          </p>

          {/* Tabs */}
          <div className="flex rounded-lg border border-slate-200 p-1 mb-6">
            {(["login", "register"] as Tab[]).map((t) => (
              <button
                key={t}
                onClick={() => { setTab(t); setError(""); }}
                className={`flex-1 py-2 rounded-md text-sm font-semibold transition capitalize ${
                  tab === t ? "bg-blue-600 text-white shadow" : "text-slate-500 hover:text-slate-700"
                }`}
              >
                {t}
              </button>
            ))}
          </div>

          <form onSubmit={handleSubmit} className="space-y-3">
            <input
              type="email"
              placeholder="you@example.com"
              value={email}
              onChange={(e) => setEmail(e.target.value)}
              required
              className="w-full px-4 py-3 rounded-xl border border-slate-200 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition"
            />
            <input
              type="password"
              placeholder={tab === "register" ? "Password (min 8 chars)" : "Password"}
              value={password}
              onChange={(e) => setPassword(e.target.value)}
              required
              className="w-full px-4 py-3 rounded-xl border border-slate-200 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition"
            />
            {tab === "register" && (
              <input
                type="password"
                placeholder="Confirm password"
                value={confirm}
                onChange={(e) => setConfirm(e.target.value)}
                required
                className="w-full px-4 py-3 rounded-xl border border-slate-200 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition"
              />
            )}

            {error && (
              <p className="text-sm text-red-600 bg-red-50 border border-red-100 rounded-lg px-3 py-2">
                {error}
              </p>
            )}

            <button
              type="submit"
              disabled={loading}
              className="w-full py-3 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold shadow-lg hover:opacity-90 disabled:opacity-60 transition"
            >
              {loading ? "Please wait..." : tab === "login" ? "Sign In" : "Create Account"}
            </button>
          </form>
        </div>
      </div>
    </div>
  );
}
```

---

## Task 17: Chat page

**Files:**
- Create: `frontend/components/ChatWindow.tsx`
- Create: `frontend/app/chat/page.tsx`

- [ ] **Step 1: Create `frontend/components/ChatWindow.tsx`**

```typescript
"use client";

import { useState, useRef, useEffect } from "react";

interface Message {
  role: "user" | "assistant";
  content: string;
}

interface Props {
  onSend: (question: string) => Promise<string>;
  placeholder?: string;
}

export default function ChatWindow({ onSend, placeholder = "Ask a question..." }: Props) {
  const [messages, setMessages] = useState<Message[]>([]);
  const [input, setInput] = useState("");
  const [loading, setLoading] = useState(false);
  const bottomRef = useRef<HTMLDivElement>(null);

  useEffect(() => {
    bottomRef.current?.scrollIntoView({ behavior: "smooth" });
  }, [messages]);

  async function handleSubmit(e: React.FormEvent) {
    e.preventDefault();
    if (!input.trim() || loading) return;
    const question = input.trim();
    setInput("");
    setMessages((m) => [...m, { role: "user", content: question }]);
    setLoading(true);
    try {
      const answer = await onSend(question);
      setMessages((m) => [...m, { role: "assistant", content: answer }]);
    } catch (err: unknown) {
      const msg = err instanceof Error ? err.message : "Something went wrong";
      setMessages((m) => [...m, { role: "assistant", content: `Error: ${msg}` }]);
    } finally {
      setLoading(false);
    }
  }

  return (
    <div className="flex flex-col h-[calc(100vh-72px)]">
      {/* Messages */}
      <div className="flex-1 overflow-y-auto px-4 py-6 space-y-4 max-w-3xl w-full mx-auto">
        {messages.length === 0 && (
          <p className="text-center text-slate-400 mt-20 text-sm">Ask anything — your documents are ready.</p>
        )}
        {messages.map((m, i) => (
          <div key={i} className={`flex ${m.role === "user" ? "justify-end" : "justify-start"}`}>
            <div
              className={`max-w-xl px-5 py-3 rounded-2xl text-sm leading-relaxed shadow-sm ${
                m.role === "user"
                  ? "bg-gradient-to-br from-blue-600 to-cyan-500 text-white rounded-br-sm"
                  : "bg-white border border-blue-50 text-slate-800 rounded-bl-sm"
              }`}
            >
              {m.content}
            </div>
          </div>
        ))}
        {loading && (
          <div className="flex justify-start">
            <div className="bg-white border border-blue-50 rounded-2xl rounded-bl-sm px-5 py-3 shadow-sm">
              <span className="text-slate-400 text-sm animate-pulse">Thinking...</span>
            </div>
          </div>
        )}
        <div ref={bottomRef} />
      </div>

      {/* Input */}
      <div className="border-t border-blue-50 bg-white px-4 py-4">
        <form onSubmit={handleSubmit} className="max-w-3xl mx-auto flex gap-3">
          <input
            value={input}
            onChange={(e) => setInput(e.target.value)}
            placeholder={placeholder}
            disabled={loading}
            className="flex-1 px-5 py-3 rounded-xl border border-slate-200 text-sm outline-none focus:border-blue-500 focus:ring-2 focus:ring-blue-100 transition disabled:opacity-60"
          />
          <button
            type="submit"
            disabled={loading || !input.trim()}
            className="px-6 py-3 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-semibold text-sm shadow hover:opacity-90 disabled:opacity-50 transition"
          >
            Send
          </button>
        </form>
      </div>
    </div>
  );
}
```

- [ ] **Step 2: Create `frontend/app/chat/page.tsx`**

```typescript
"use client";

import { useRouter } from "next/navigation";
import { useEffect } from "react";
import { useAuth } from "@/lib/auth";
import { chatApi } from "@/lib/api";
import ChatWindow from "@/components/ChatWindow";

export default function ChatPage() {
  const { user, isLoading } = useAuth();
  const router = useRouter();

  useEffect(() => {
    if (!isLoading && !user) router.replace("/login");
  }, [user, isLoading, router]);

  if (isLoading || !user) return null;

  async function handleSend(question: string): Promise<string> {
    const res = await chatApi.send(question);
    return res.answer;
  }

  return <ChatWindow onSend={handleSend} placeholder="Ask a question or just say hi..." />;
}
```

---

## Task 18: Admin page

**Files:**
- Create: `frontend/components/DocumentList.tsx`
- Create: `frontend/components/ShareLinkCard.tsx`
- Create: `frontend/app/admin/page.tsx`

- [ ] **Step 1: Create `frontend/components/DocumentList.tsx`**

```typescript
import type { DocumentInfo } from "@/lib/api";

export default function DocumentList({ docs }: { docs: DocumentInfo[] }) {
  if (docs.length === 0) {
    return <p className="text-center text-slate-400 text-sm py-6">No documents indexed yet.</p>;
  }
  return (
    <ul className="space-y-2">
      {docs.map((d) => (
        <li key={d.name} className="flex items-center justify-between px-4 py-3 bg-slate-50 rounded-xl border border-slate-100">
          <span className="text-sm font-semibold text-slate-800">📄 {d.name}</span>
          <span className="text-xs font-bold px-3 py-1 rounded-full bg-blue-50 text-blue-600 border border-blue-100">
            {d.chunks} chunks
          </span>
        </li>
      ))}
    </ul>
  );
}
```

- [ ] **Step 2: Create `frontend/components/ShareLinkCard.tsx`**

```typescript
"use client";

import { useState } from "react";

export default function ShareLinkCard({ shareToken }: { shareToken: string }) {
  const shareUrl = `${window.location.origin}/shared?token=${shareToken}`;
  const [copied, setCopied] = useState(false);

  function copy() {
    navigator.clipboard.writeText(shareUrl);
    setCopied(true);
    setTimeout(() => setCopied(false), 2000);
  }

  return (
    <div className="bg-gradient-to-r from-blue-50 to-cyan-50 border border-blue-200 rounded-2xl p-6 mb-6">
      <h3 className="font-bold text-blue-800 mb-1">🔗 Your Public Share Link</h3>
      <p className="text-sm text-blue-600 mb-4">Anyone with this link can chat with your PDFs — read-only, no login needed.</p>
      <div className="flex gap-2">
        <input
          readOnly
          value={shareUrl}
          className="flex-1 px-4 py-2 rounded-xl border border-blue-200 bg-white text-sm text-slate-600 outline-none"
        />
        <button
          onClick={copy}
          className="px-4 py-2 rounded-xl bg-blue-600 text-white text-sm font-semibold hover:bg-blue-700 transition"
        >
          {copied ? "Copied!" : "Copy"}
        </button>
      </div>
    </div>
  );
}
```

- [ ] **Step 3: Create `frontend/app/admin/page.tsx`**

```typescript
"use client";

import { useEffect, useRef, useState } from "react";
import { useRouter } from "next/navigation";
import { useAuth } from "@/lib/auth";
import { documentsApi, type DocumentInfo } from "@/lib/api";
import DocumentList from "@/components/DocumentList";
import ShareLinkCard from "@/components/ShareLinkCard";

export default function AdminPage() {
  const { user, isLoading } = useAuth();
  const router = useRouter();
  const [docs, setDocs] = useState<DocumentInfo[]>([]);
  const [uploading, setUploading] = useState(false);
  const [status, setStatus] = useState<{ type: "success" | "error"; msg: string } | null>(null);
  const fileRef = useRef<HTMLInputElement>(null);

  useEffect(() => {
    if (!isLoading && !user) router.replace("/login");
  }, [user, isLoading, router]);

  useEffect(() => {
    if (user) documentsApi.list().then(setDocs).catch(console.error);
  }, [user]);

  if (isLoading || !user) return null;

  async function handleUpload() {
    const files = Array.from(fileRef.current?.files ?? []);
    if (!files.length) return;
    setUploading(true);
    setStatus(null);
    try {
      const res = await documentsApi.upload(files);
      setStatus({ type: "success", msg: `✅ Indexed ${res.num_chunks} chunks from ${res.num_files} file(s).` });
      const updated = await documentsApi.list();
      setDocs(updated);
      if (fileRef.current) fileRef.current.value = "";
    } catch (err: unknown) {
      setStatus({ type: "error", msg: err instanceof Error ? err.message : "Upload failed" });
    } finally {
      setUploading(false);
    }
  }

  async function handleDelete() {
    if (!confirm("Delete all documents? This cannot be undone.")) return;
    try {
      await documentsApi.deleteAll();
      setDocs([]);
      setStatus({ type: "success", msg: "Knowledge base cleared." });
    } catch (err: unknown) {
      setStatus({ type: "error", msg: err instanceof Error ? err.message : "Delete failed" });
    }
  }

  return (
    <div className="max-w-3xl mx-auto px-6 py-10">
      <div className="bg-gradient-to-r from-blue-600 to-cyan-400 rounded-2xl px-8 py-8 mb-8 text-white shadow-xl">
        <h1 className="text-3xl font-black mb-1">🔐 Admin Dashboard</h1>
        <p className="text-white/80">Manage your knowledge base — upload, index, and reset PDFs.</p>
      </div>

      <ShareLinkCard shareToken={user.share_token} />

      {/* Upload */}
      <div className="bg-white rounded-2xl border border-blue-50 shadow-sm p-6 mb-5">
        <h2 className="font-bold text-slate-900 mb-1">📂 Upload PDFs</h2>
        <p className="text-sm text-slate-500 mb-4">Upload one or more PDF files to add to your knowledge base.</p>
        <input ref={fileRef} type="file" accept=".pdf" multiple className="text-sm text-slate-600 mb-4 block" />
        <button
          onClick={handleUpload}
          disabled={uploading}
          className="w-full py-3 rounded-xl bg-gradient-to-r from-blue-600 to-cyan-400 text-white font-bold shadow hover:opacity-90 disabled:opacity-60 transition"
        >
          {uploading ? "Processing..." : "⚙️ Process & Index PDFs"}
        </button>
      </div>

      {status && (
        <div className={`text-sm rounded-xl px-4 py-3 mb-5 border ${status.type === "success" ? "bg-green-50 border-green-100 text-green-700" : "bg-red-50 border-red-100 text-red-700"}`}>
          {status.msg}
        </div>
      )}

      {/* Docs */}
      <div className="bg-white rounded-2xl border border-blue-50 shadow-sm p-6 mb-5">
        <h2 className="font-bold text-slate-900 mb-1">📚 Indexed Documents</h2>
        <p className="text-sm text-slate-500 mb-4">All PDFs currently in your knowledge base.</p>
        <DocumentList docs={docs} />
      </div>

      {/* Danger zone */}
      <div className="bg-red-50 rounded-2xl border border-red-100 p-6">
        <h2 className="font-bold text-red-700 mb-1">🗑️ Danger Zone</h2>
        <p className="text-sm text-red-500 mb-4">Permanently delete all indexed documents.</p>
        <button
          onClick={handleDelete}
          className="w-full py-3 rounded-xl border-2 border-red-300 text-red-600 font-bold hover:bg-red-100 transition"
        >
          Delete All & Reset
        </button>
      </div>
    </div>
  );
}
```

---

## Task 19: Shared chat page

**Files:**
- Create: `frontend/app/shared/page.tsx`

- [ ] **Step 1: Create `frontend/app/shared/page.tsx`**

```typescript
"use client";

import { useEffect, useState } from "react";
import { useSearchParams } from "next/navigation";
import { shareApi } from "@/lib/api";
import ChatWindow from "@/components/ChatWindow";
import Link from "next/link";

export default function SharedPage() {
  const params = useSearchParams();
  const token = params.get("token") ?? "";
  const [ownerEmail, setOwnerEmail] = useState<string | null>(null);
  const [error, setError] = useState("");

  useEffect(() => {
    if (!token) { setError("No share token provided."); return; }
    shareApi
      .getInfo(token)
      .then((r) => setOwnerEmail(r.owner_email))
      .catch(() => setError("Invalid or expired share link."));
  }, [token]);

  if (error) {
    return (
      <div className="flex flex-col items-center justify-center min-h-[60vh] gap-4">
        <p className="text-red-500 font-semibold">{error}</p>
        <Link href="/" className="text-blue-600 text-sm underline">Go home</Link>
      </div>
    );
  }

  if (!ownerEmail) {
    return <div className="flex items-center justify-center min-h-[60vh] text-slate-400 animate-pulse">Loading...</div>;
  }

  async function handleSend(question: string): Promise<string> {
    const res = await shareApi.chat(token, question);
    return res.answer;
  }

  return (
    <div>
      <div className="text-center py-8 bg-gradient-to-b from-sky-50 to-transparent">
        <h1 className="text-2xl font-black text-slate-900 mb-2">
          💬 Shared <span className="bg-gradient-to-r from-blue-600 to-cyan-400 bg-clip-text text-transparent">Knowledge Base</span>
        </h1>
        <p className="text-sm text-slate-500">
          Shared by <strong>{ownerEmail}</strong> · Read-only, no login needed ·{" "}
          <Link href="/login" className="text-blue-600 underline">Create your own →</Link>
        </p>
      </div>
      <ChatWindow
        onSend={handleSend}
        placeholder="Ask something about these documents..."
      />
    </div>
  );
}
```

---

## Self-Review

**Spec coverage:**
- [x] Register/Login → Tasks 5, 10, 16
- [x] JWT auth protecting routes → Tasks 4, 5
- [x] Per-user document upload → Tasks 6, 18
- [x] Per-user chat → Tasks 7, 17
- [x] Share link generation (shown in admin) → Tasks 8, 18
- [x] Public shared chat → Tasks 8, 19
- [x] Landing page → Task 15
- [x] Navbar (auth-aware) → Task 14
- [x] `.env` for secrets → Tasks 1, 2
- [x] CORS config → Task 9
- [x] Backend tests → Task 10

**Placeholder scan:** No TBDs. All code blocks are complete.

**Type consistency:**
- `User` interface in `api.ts` matches `UserInfo` Pydantic schema (id, email, share_token) ✅
- `ChatResponse` — `answer: string, sources: Source[]` consistent across api.ts, schemas.py, chat router ✅
- `DocumentInfo` — `name, chunks` consistent across api.ts and schemas.py ✅
- `process_and_store_pdfs` signature changed to `(file_pairs: list[tuple[bytes, str]], user_id: int)` — used in documents router with `(content, f.filename)` pairs ✅
- `get_current_user_id` dependency returns `int` — all routers use `user_id: int = Depends(get_current_user_id)` ✅

**Note on running both services:**
- Backend: `cd backend && .venv/bin/uvicorn main:app --reload --port 8000`
- Frontend: `cd frontend && npm run dev` (runs on port 3000)
- CORS is configured for `http://localhost:3000`
