from core.embedder import get_vectorstore_for_user
from core.llm import get_llm_response

TOP_K = 4
RELEVANCE_THRESHOLD = 0.7

RAG_PROMPT_TEMPLATE = """You are a helpful and friendly assistant. The user has uploaded PDF documents and the following excerpts are relevant to their question.

Answer using the context below. Synthesize the information naturally — do not copy-paste sentences verbatim.
Refer to people mentioned in the documents in third person (e.g. "Anil is...", "He has...").

Context from documents:
{context}

{history}Question: {question}

Answer:"""

GENERAL_PROMPT_TEMPLATE = """You are a helpful and friendly assistant.

{history}Question: {question}

Answer:"""


def _format_history(history: list[dict]) -> str:
    if not history:
        return ""
    lines = ["Previous conversation:"]
    for msg in history:
        role = "User" if msg["role"] == "user" else "Assistant"
        lines.append(f"{role}: {msg['content']}")
    lines.append("")
    return "\n".join(lines) + "\n"


def get_answer(question: str, user_id: int, history: list[dict] | None = None) -> dict:
    """
    Retrieve relevant chunks and generate an answer, including conversation history.
    Uses similarity score threshold to avoid injecting unrelated document context.
    Returns: {"answer": str, "sources": [{"file": str, "page": int}]}
    """
    history = history or []
    history_text = _format_history(history)

    try:
        vectorstore = get_vectorstore_for_user(user_id)
        collection = vectorstore._collection

        if collection.count() == 0:
            prompt = GENERAL_PROMPT_TEMPLATE.format(history=history_text, question=question)
            return {"answer": get_llm_response(prompt), "sources": []}

        results_with_scores = vectorstore.similarity_search_with_score(question, k=TOP_K)

        relevant = [
            (doc, score)
            for doc, score in results_with_scores
            if score < RELEVANCE_THRESHOLD
        ]

        if not relevant:
            prompt = GENERAL_PROMPT_TEMPLATE.format(history=history_text, question=question)
            return {"answer": get_llm_response(prompt), "sources": []}

        context_parts = []
        sources = []
        seen_sources = set()

        for doc, _ in relevant:
            context_parts.append(doc.page_content)
            source_key = f"{doc.metadata.get('source', 'Unknown')}_{doc.metadata.get('page', 0)}"
            if source_key not in seen_sources:
                sources.append({
                    "file": doc.metadata.get("source", "Unknown"),
                    "page": doc.metadata.get("page", 0),
                })
                seen_sources.add(source_key)

        context = "\n\n---\n\n".join(context_parts)
        prompt = RAG_PROMPT_TEMPLATE.format(context=context, history=history_text, question=question)
        return {"answer": get_llm_response(prompt), "sources": sources}

    except Exception as e:
        return {"answer": f"An error occurred: {str(e)}", "sources": []}
