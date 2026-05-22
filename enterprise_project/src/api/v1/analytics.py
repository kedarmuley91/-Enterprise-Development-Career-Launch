from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from src.services.analytics_service import analytics_service
from src.api.deps import get_db, get_current_user
from src.models.user import User, UserRole
from fastapi import HTTPException, status

router = APIRouter()

@router.get("/dashboard")
async def get_analytics_dashboard(
    db: AsyncSession = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    """
    Get analytics dashboard metrics. Only accessible by Admins.
    """
    if current_user.role != UserRole.ADMIN:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Not enough permissions to access analytics"
        )
    
    metrics = await analytics_service.get_dashboard_metrics(db=db)
    return metrics
