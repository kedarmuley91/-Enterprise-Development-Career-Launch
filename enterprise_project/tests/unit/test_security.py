import pytest
from datetime import timedelta
from jose import jwt
from src.core.security import get_password_hash, verify_password, create_access_token, create_refresh_token
from src.config.settings import settings

def test_password_hashing():
    pw = "my-secret-password-123!"
    hashed = get_password_hash(pw)
    assert hashed != pw
    assert verify_password(pw, hashed) is True
    assert verify_password("wrong-password", hashed) is False

def test_tokens():
    subject = "user-123"
    access_token = create_access_token(subject, expires_delta=timedelta(minutes=10))
    refresh_token = create_refresh_token(subject)
    
    assert access_token is not None
    assert refresh_token is not None
    
    # Verify access token
    payload = jwt.decode(access_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert payload["sub"] == subject
    
    # Verify refresh token
    payload_refresh = jwt.decode(refresh_token, settings.SECRET_KEY, algorithms=[settings.ALGORITHM])
    assert payload_refresh["sub"] == subject
    assert payload_refresh["type"] == "refresh"
