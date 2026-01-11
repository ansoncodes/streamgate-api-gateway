from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.user import UsageLog, User
from app.auth.dependencies import get_current_user

router = APIRouter(prefix="/analytics", tags=["analytics"])


@router.get("/usage")
async def get_usage_stats(
    current_user: User = Depends(get_current_user),
    db: Session = Depends(get_db)
):
    total_requests = db.query(func.count(UsageLog.id)).filter(
        UsageLog.user_id == current_user.id
    ).scalar()
    
    avg_response_time = db.query(func.avg(UsageLog.response_time)).filter(
        UsageLog.user_id == current_user.id
    ).scalar()
    
    return {
        "total_requests": total_requests or 0,
        "average_response_time_ms": float(avg_response_time) if avg_response_time else 0
    }