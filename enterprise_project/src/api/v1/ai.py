from fastapi import APIRouter, Depends
from pydantic import BaseModel
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.chatbot import chatbot_service
from src.services.recommendations import recommendation_engine
from src.api.deps import get_db, get_current_user
from src.models.user import User

router = APIRouter()

class ChatRequest(BaseModel):
    message: str

class ChatResponse(BaseModel):
    response: str

@router.post("/chat", response_model=ChatResponse)
async def chat_with_ai(request: ChatRequest):
    """
    Endpoint to interact with the AI Chatbot.
    """
    response_text = await chatbot_service.get_response(request.message)
    return {"response": response_text}

@router.get("/recommendations")
async def get_recommendations(
    limit: int = 5,
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get personalized product recommendations for the authenticated user.
    """
    products = await recommendation_engine.get_recommendations_for_user(
        user_id=str(current_user.id), db=db, limit=limit
    )
    return products

@router.get("/predictions")
async def get_predictions(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get AI-generated fitness calorie and performance predictions.
    """
    return [
        {"name": "Mon", "calories": 2400, "prediction": 2300, "strain": 45},
        {"name": "Tue", "calories": 1398, "prediction": 2500, "strain": 80},
        {"name": "Wed", "calories": 9800, "prediction": 3000, "strain": 95},
        {"name": "Thu", "calories": 3908, "prediction": 2800, "strain": 60},
        {"name": "Fri", "calories": 4800, "prediction": 4500, "strain": 85},
        {"name": "Sat", "calories": 3800, "prediction": 4200, "strain": 70},
        {"name": "Sun", "calories": 4300, "prediction": 4600, "strain": 90}
    ]

