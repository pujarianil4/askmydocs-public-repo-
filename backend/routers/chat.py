from fastapi import APIRouter, Depends

from core.retriever import get_answer
from middleware.auth import get_current_user_id
from models.schemas import ChatRequest, ChatResponse, SourceInfo

router = APIRouter(prefix="/api/chat", tags=["chat"])


@router.post("/", response_model=ChatResponse)
def chat(body: ChatRequest, user_id: int = Depends(get_current_user_id)):
    history = [h.model_dump() for h in body.history]
    result = get_answer(body.question, user_id, history)
    sources = [SourceInfo(file=s["file"], page=s["page"]) for s in result["sources"]]
    return ChatResponse(answer=result["answer"], sources=sources)
