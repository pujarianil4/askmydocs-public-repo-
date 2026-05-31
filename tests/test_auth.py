import pytest
from core.auth import hash_password, verify_password, generate_share_token


def test_hash_and_verify_correct_password():
    h = hash_password("mypassword")
    assert verify_password("mypassword", h)


def test_wrong_password_fails_verification():
    h = hash_password("mypassword")
    assert not verify_password("wrongpassword", h)


def test_same_password_produces_different_hashes():
    h1 = hash_password("same")
    h2 = hash_password("same")
    assert h1 != h2  # different random salts


def test_share_tokens_are_unique():
    tokens = {generate_share_token() for _ in range(100)}
    assert len(tokens) == 100


def test_verify_malformed_hash_returns_false():
    assert not verify_password("pw", "notahash")
    assert not verify_password("pw", "")


@pytest.fixture
def clean_db(tmp_path, monkeypatch):
    from core import database
    monkeypatch.setattr(database, "DB_PATH", str(tmp_path / "test.db"))
    database.init_db()


def test_register_new_user(clean_db):
    from core.auth import register_user
    user = register_user("new@example.com", "password123")
    assert user["email"] == "new@example.com"
    assert "id" in user
    assert len(user["share_token"]) > 10


def test_register_duplicate_email_raises(clean_db):
    from core.auth import register_user
    register_user("dup@example.com", "pass")
    with pytest.raises(ValueError, match="already registered"):
        register_user("dup@example.com", "pass2")


def test_login_with_correct_credentials(clean_db):
    from core.auth import register_user, login_user
    register_user("login@example.com", "mypass")
    user = login_user("login@example.com", "mypass")
    assert user["email"] == "login@example.com"
    assert "share_token" in user


def test_login_wrong_password_raises(clean_db):
    from core.auth import register_user, login_user
    register_user("x@example.com", "correct")
    with pytest.raises(ValueError, match="Invalid"):
        login_user("x@example.com", "wrong")


def test_login_unknown_email_raises(clean_db):
    from core.auth import login_user
    with pytest.raises(ValueError, match="Invalid"):
        login_user("nobody@example.com", "pass")
