import pytest
from core import database


@pytest.fixture(autouse=True)
def temp_db(tmp_path, monkeypatch):
    monkeypatch.setattr(database, "DB_PATH", str(tmp_path / "test.db"))
    database.init_db()


def test_create_and_get_user_by_email():
    user_id = database.create_user("a@b.com", "hashed", "tok-1")
    assert isinstance(user_id, int)
    user = database.get_user_by_email("a@b.com")
    assert user["email"] == "a@b.com"
    assert user["password_hash"] == "hashed"
    assert user["share_token"] == "tok-1"


def test_get_user_by_token():
    database.create_user("x@y.com", "hashed", "my-token")
    user = database.get_user_by_token("my-token")
    assert user["email"] == "x@y.com"


def test_get_user_not_found_returns_none():
    assert database.get_user_by_email("nobody@example.com") is None
    assert database.get_user_by_token("bad-token") is None


def test_duplicate_email_raises():
    database.create_user("dup@example.com", "hash1", "tok1")
    with pytest.raises(Exception):
        database.create_user("dup@example.com", "hash2", "tok2")
