import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_settings_endpoints(client: AsyncClient):
    # 1. Register a user
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "settings_user@example.com",
            "password": "strongpassword123",
            "full_name": "Settings Tester",
            "role": "user"
        }
    )
    assert register_response.status_code == 200, register_response.text
    
    # 2. Log in
    login_response = await client.post(
        "/api/v1/auth/login",
        data={
            "username": "settings_user@example.com",
            "password": "strongpassword123"
        }
    )
    assert login_response.status_code == 200, login_response.text
    token_data = login_response.json()
    headers = {"Authorization": f"Bearer {token_data['access_token']}"}

    # 3. Get settings
    settings_response = await client.get("/api/v1/settings/", headers=headers)
    assert settings_response.status_code == 200
    settings = settings_response.json()
    assert "twoFactor" in settings
    assert settings["twoFactor"] is True  # Default value
    
    # 4. Toggle setting
    toggle_response = await client.post(
        "/api/v1/settings/",
        json={
            "key": "twoFactor",
            "value": False
        },
        headers=headers
    )
    assert toggle_response.status_code == 200
    updated_setting = toggle_response.json()
    assert updated_setting["key"] == "twoFactor"
    assert updated_setting["value"] is False

    # 5. Check that setting persisted in GET
    settings_response2 = await client.get("/api/v1/settings/", headers=headers)
    assert settings_response2.status_code == 200
    settings_updated = settings_response2.json()
    assert settings_updated["twoFactor"] is False
