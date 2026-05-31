import os
import fitz  # PyMuPDF
import streamlit as st
from langchain_text_splitters import RecursiveCharacterTextSplitter
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_chroma import Chroma
from langchain_core.documents import Document

VECTORSTORE_PATH = "./data/vectorstore"
UPLOADS_PATH = "./data/uploads"
COLLECTION_NAME = "pdf_knowledge_base"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"


@st.cache_resource
def get_embeddings():
    """Load HuggingFace embedding model (cached for performance)."""
    return HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)


@st.cache_resource
def get_vectorstore():
    """Get or create ChromaDB vector store."""
    os.makedirs(VECTORSTORE_PATH, exist_ok=True)
    return Chroma(
        collection_name=COLLECTION_NAME,
        embedding_function=get_embeddings(),
        persist_directory=VECTORSTORE_PATH,
    )


def extract_text_from_pdf(file_bytes, filename):
    """Extract text with page numbers from a PDF file."""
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


def process_and_store_pdfs(uploaded_files):
    """
    Read PDFs, chunk text, embed, and store in ChromaDB.
    Returns dict with num_files and num_chunks processed.
    """
    os.makedirs(UPLOADS_PATH, exist_ok=True)
    os.makedirs(VECTORSTORE_PATH, exist_ok=True)

    splitter = RecursiveCharacterTextSplitter(chunk_size=1000, chunk_overlap=200)
    vectorstore = get_vectorstore()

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


def get_indexed_documents():
    """Return list of unique documents currently in the vector store."""
    try:
        vectorstore = get_vectorstore()
        collection = vectorstore._collection
        results = collection.get(include=["metadatas"])

        doc_counts = {}
        for metadata in results["metadatas"]:
            source = metadata.get("source", "Unknown")
            doc_counts[source] = doc_counts.get(source, 0) + 1

        return [{"name": name, "chunks": count} for name, count in doc_counts.items()]
    except Exception:
        return []


def delete_all_documents():
    """Delete all documents from the vector store."""
    vectorstore = get_vectorstore()
    collection = vectorstore._collection
    all_ids = collection.get()["ids"]
    if all_ids:
        collection.delete(ids=all_ids)
