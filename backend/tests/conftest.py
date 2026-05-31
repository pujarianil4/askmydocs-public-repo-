import os
import sys
from unittest.mock import MagicMock
import pytest
from fastapi.testclient import TestClient

os.environ["JWT_SECRET"] = "test-secret"
os.environ["GROQ_API_KEY"] = "test-key"

# Mock heavy ML dependencies so tests run without torch/chromadb/langchain
for mod in [
    "fitz", "chromadb", "langchain", "langchain_chroma", "langchain_huggingface",
    "langchain_text_splitters", "langchain_core", "langchain_core.documents",
    "sentence_transformers", "torch", "transformers",
]:
    sys.modules[mod] = MagicMock()

# Mock the embedder module before any router imports it
mock_embedder = MagicMock()
mock_embedder.process_and_store_pdfs.return_value = {"num_files": 0, "num_chunks": 0, "warnings": []}
mock_embedder.get_indexed_documents.return_value = []
mock_embedder.delete_all_documents.return_value = None
sys.modules["core.embedder"] = mock_embedder

mock_retriever = MagicMock()
mock_retriever.get_answer.return_value = {"answer": "test answer", "sources": []}
sys.modules["core.retriever"] = mock_retriever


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
