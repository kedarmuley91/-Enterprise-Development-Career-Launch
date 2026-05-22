import pytest
from httpx import AsyncClient

@pytest.mark.asyncio
async def test_ai_endpoints(client: AsyncClient):
    # 1. Test chat endpoint (unauthenticated)
    chat_response = await client.post(
        "/api/v1/ai/chat",
        json={"message": "hello, generate a fitness plan"}
    )
    assert chat_response.status_code == 200
    chat_data = chat_response.json()
    assert "response" in chat_data
    assert "fitness" in chat_data["response"].lower() or "dummy" in chat_data["response"].lower()

    # 2. Register/Log in to test authenticated predictions and recommendations
    register_response = await client.post(
        "/api/v1/auth/register",
        json={
            "email": "ai_user@example.com",
            "password": "strongpassword123",
            "full_name": "AI Tester",
            "role": "user"
        }
    )
    assert register_response.status_code == 200
    
    login_response = await client.post(
        "/api/v1/auth/login",
        data={
            "username": "ai_user@example.com",
            "password": "strongpassword123"
        }
    )
    token_data = login_response.json()
    headers = {"Authorization": f"Bearer {token_data['access_token']}"}

    # 3. Test recommendations
    rec_response = await client.get("/api/v1/ai/recommendations?limit=2", headers=headers)
    assert rec_response.status_code == 200
    recs = rec_response.json()
    assert len(recs) <= 2
    if len(recs) > 0:
        assert "title" in recs[0]
        assert "category" in recs[0]

    # 4. Test predictions
    pred_response = await client.get("/api/v1/ai/predictions", headers=headers)
    assert pred_response.status_code == 200
    preds = pred_response.json()
    assert len(preds) == 7
    assert preds[0]["name"] == "Mon"
    assert "calories" in preds[0]
    assert "prediction" in preds[0]
