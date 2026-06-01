from core.embedder import get_vectorstore_for_user
from core.llm import get_llm_response

TOP_K = 4
RELEVANCE_THRESHOLD = 0.7

RAG_PROMPT_TEMPLATE = """You are a helpful, friendly assistant. Answer conversationally and concisely — 2-4 sentences is ideal, never more than needed. Don't pad the response.

Use the context below to answer accurately. Refer to people in third person.

Context:
{context}

{history}Question: {question}

Answer:"""

GENERAL_PROMPT_TEMPLATE = """You are a helpful, friendly assistant. Keep replies conversational and concise — 2-4 sentences unless the question clearly needs more.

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
