from fastapi import APIRouter, Depends
from sqlalchemy import select, func
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import User, Role, Report, ReportStatus
from app.security import require_roles

router = APIRouter(prefix="/api/v1/dashboard", tags=["Dashboard"])


@router.get("/stats")
async def stats(db: AsyncSession = Depends(get_db),
                user: User = Depends(require_roles(Role.admin, Role.operator))):
    total = await db.scalar(select(func.count(Report.id))) or 0
    users = await db.scalar(select(func.count(User.id)).where(User.role == Role.user)) or 0
    new = await db.scalar(select(func.count(Report.id)).where(Report.status == ReportStatus.new)) or 0
    progress = await db.scalar(select(func.count(Report.id)).where(Report.status == ReportStatus.in_progress)) or 0
    resolved = await db.scalar(select(func.count(Report.id)).where(Report.status == ReportStatus.resolved)) or 0
    return {"total_reports": total, "users": users, "new": new,
            "in_progress": progress, "resolved": resolved}


@router.get("/users")
async def users_list(db: AsyncSession = Depends(get_db),
                     user: User = Depends(require_roles(Role.admin))):
    result = await db.scalars(select(User).order_by(User.created_at.desc()).limit(500))
    return [{"id": u.id, "full_name": u.full_name, "username": u.username,
             "role": u.role.value, "is_active": u.is_active} for u in result.all()]
