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
    history = [h.model_dump() for h in body.history]
    result = get_answer(body.question, owner["id"], history)
    sources = [SourceInfo(file=s["file"], page=s["page"]) for s in result["sources"]]
    return ChatResponse(answer=result["answer"], sources=sources)
