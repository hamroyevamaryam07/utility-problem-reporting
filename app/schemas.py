from datetime import datetime
from pydantic import BaseModel, ConfigDict, Field
from app.models import Role, UtilityType, ReportStatus


class RegisterIn(BaseModel):
    full_name: str = Field(min_length=2, max_length=160)
    username: str = Field(min_length=3, max_length=80)
    password: str = Field(min_length=8, max_length=128)
    phone: str | None = None


class LoginIn(BaseModel):
    username: str
    password: str


class UserOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    full_name: str
    username: str
    role: Role
    phone: str | None
    is_active: bool


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"


class ReportCreate(BaseModel):
    utility_type: UtilityType
    address: str = Field(min_length=5, max_length=500)
    latitude: float | None = None
    longitude: float | None = None
    description: str = Field(min_length=5, max_length=5000)


class ReportOut(BaseModel):
    model_config = ConfigDict(from_attributes=True)
    id: int
    user_id: int
    assigned_to_id: int | None
    utility_type: UtilityType
    address: str
    latitude: float | None
    longitude: float | None
    description: str
    image_path: str | None
    status: ReportStatus
    created_at: datetime
    updated_at: datetime


class StatusUpdate(BaseModel):
    status: ReportStatus
    comment: str | None = None


class AssignmentIn(BaseModel):
    technician_id: int
