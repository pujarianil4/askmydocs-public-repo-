from core.embedder import get_vectorstore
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


def get_answer(question: str) -> dict:
    """
    Retrieve relevant chunks and generate an answer.
    Falls back to general LLM response if no documents are indexed.
    Returns: {"answer": str, "sources": [{"file": str, "page": int}]}
    """
    try:
        vectorstore = get_vectorstore()
        collection = vectorstore._collection
        count = collection.count()

        # No documents — answer as a general assistant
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
                sources.append(
                    {
                        "file": doc.metadata.get("source", "Unknown"),
                        "page": doc.metadata.get("page", 0),
                    }
                )
                seen_sources.add(source_key)

        context = "\n\n---\n\n".join(context_parts)
        prompt = RAG_PROMPT_TEMPLATE.format(context=context, question=question)
        answer = get_llm_response(prompt)

        return {"answer": answer, "sources": sources}

    except Exception as e:
        return {"answer": f"An error occurred: {str(e)}", "sources": []}
