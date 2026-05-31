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
