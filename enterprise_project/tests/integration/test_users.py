import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_user_endpoints(client: AsyncClient):
    # 1. Register a user
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "user1@example.com",
            "password": "strongpassword123",
            "full_name": "Sarah Connor",
            "role": "user"
        }
    )
    assert register_response.status_code == 200, register_response.text
    
    # 2. Log in
    login_response = await client.post(
        "/api/v1/auth/login",
        data={
            "username": "user1@example.com",
            "password": "strongpassword123"
        }
    )
    assert login_response.status_code == 200, login_response.text
    token_data = login_response.json()
    headers = {"Authorization": f"Bearer {token_data['access_token']}"}

    # 3. Read users list
    users_list_response = await client.get("/api/v1/users/", headers=headers)
    assert users_list_response.status_code == 200
    users = users_list_response.json()
    assert len(users) >= 1
    assert any(u["email"] == "user1@example.com" for u in users)

    # 4. Create another user through the admin/user list endpoint
    create_response = await client.post(
        "/api/v1/users/",
        json={
            "email": "user2@example.com",
            "password": "anotherpassword123",
            "full_name": "John Connor",
            "role": "user"
        },
        headers=headers
    )
    assert create_response.status_code == 201
    created_data = create_response.json()
    assert created_data["email"] == "user2@example.com"
    assert created_data["full_name"] == "John Connor"
