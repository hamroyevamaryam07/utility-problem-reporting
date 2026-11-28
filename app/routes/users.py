from fastapi import APIRouter, Depends, HTTPException
from pydantic import BaseModel, Field
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app.models import User, Role
from app.security import require_roles, hash_password

router = APIRouter(prefix="/api/v1/users", tags=["Users"])


class StaffCreate(BaseModel):
    full_name: str = Field(min_length=2, max_length=160)
    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=8)
    role: Role


@router.post("/staff", status_code=201)
async def create_staff(data: StaffCreate, db: AsyncSession = Depends(get_db),
                       admin: User = Depends(require_roles(Role.admin))):
    if data.role == Role.user:
        raise HTTPException(400, "Bu endpoint xodimlar uchun")
    if await db.scalar(select(User).where(User.username == data.username)):
        raise HTTPException(409, "Username band")
    user = User(full_name=data.full_name, username=data.username,
                password_hash=hash_password(data.password), role=data.role)
    db.add(user)
    await db.commit()
    await db.refresh(user)
    return {"id": user.id, "username": user.username, "role": user.role.value}


@router.patch("/{user_id}/active")
async def set_user_active(user_id: int, active: bool,
                          db: AsyncSession = Depends(get_db),
                          admin: User = Depends(require_roles(Role.admin))):
    user = await db.get(User, user_id)
    if not user:
        raise HTTPException(404, "Foydalanuvchi topilmadi")
    user.is_active = active
    await db.commit()
    return {"id": user.id, "is_active": user.is_active}
