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
