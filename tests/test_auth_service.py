from services.auth_service import create_access_token, decode_access_token, hash_password, verify_password


def test_hash_password_returns_different_string():
    password = "test_password"
    hashed = hash_password(password)
    assert isinstance(hashed, str)
    assert hashed != password


def test_verify_password_success():
    password = "test_password"
    hashed = hash_password(password)
    assert verify_password(password, hashed) is True


def test_verify_password_failure():
    hashed = hash_password("test_password")
    assert verify_password("wrong_password", hashed) is False


def test_create_and_decode_access_token():
    token = create_access_token(data={"sub": "1", "username": "alice"})
    payload = decode_access_token(token)
    assert payload["sub"] == "1"
    assert payload["username"] == "alice"