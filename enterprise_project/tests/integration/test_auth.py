import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_auth_flow(client: AsyncClient):
    # 1. Register a new user
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "strongpassword123",
            "full_name": "Test User",
            "role": "user"
        }
    )
    assert register_response.status_code == 200, register_response.text
    data = register_response.json()
    assert data["email"] == "test@example.com"
    assert data["full_name"] == "Test User"
    assert "password" not in data

    # 2. Try to register with duplicate email
    duplicate_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "test@example.com",
            "password": "anotherpassword",
            "full_name": "Duplicate User",
            "role": "user"
        }
    )
    assert duplicate_response.status_code == 400

    # 3. Log in
    login_response = await client.post(
        "/api/v1/auth/login",
        data={
            "username": "test@example.com",
            "password": "strongpassword123"
        }
    )
    assert login_response.status_code == 200, login_response.text
    token_data = login_response.json()
    assert "access_token" in token_data
    assert "refresh_token" in token_data
    assert token_data["token_type"] == "bearer"

    # 4. Access /me endpoint
    headers = {"Authorization": f"Bearer {token_data['access_token']}"}
    me_response = await client.get("/api/v1/users/me", headers=headers)
    assert me_response.status_code == 200, me_response.text
    me_data = me_response.json()
    assert me_data["email"] == "test@example.com"
    assert me_data["full_name"] == "Test User"

    # 5. Access /me endpoint with invalid token
    bad_headers = {"Authorization": "Bearer invalidtoken"}
    bad_me_response = await client.get("/api/v1/users/me", headers=bad_headers)
    assert bad_me_response.status_code == 401
