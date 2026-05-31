import hashlib
import hmac
import os
import uuid


def hash_password(password: str) -> str:
    salt = os.urandom(32)
    key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
    return salt.hex() + ":" + key.hex()


def verify_password(password: str, stored_hash: str) -> bool:
    try:
        salt_hex, key_hex = stored_hash.split(":", 1)
        salt = bytes.fromhex(salt_hex)
        key = hashlib.pbkdf2_hmac("sha256", password.encode(), salt, 100_000)
        return hmac.compare_digest(key.hex(), key_hex)
    except Exception:
        return False


def generate_share_token() -> str:
    return str(uuid.uuid4())


def register_user(email: str, password: str) -> dict:
    from core.database import create_user, get_user_by_email, init_db

    init_db()
    if get_user_by_email(email):
        raise ValueError("Email already registered.")

    password_hash = hash_password(password)
    share_token = generate_share_token()
    user_id = create_user(email, password_hash, share_token)
    return {"id": user_id, "email": email, "share_token": share_token}


def login_user(email: str, password: str) -> dict:
    from core.database import get_user_by_email, init_db

    init_db()
    user = get_user_by_email(email)
    if not user or not verify_password(password, user["password_hash"]):
        raise ValueError("Invalid email or password.")

    return {
        "id": user["id"],
        "email": user["email"],
        "share_token": user["share_token"],
    }
