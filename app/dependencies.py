from fastapi import Header, HTTPException
from app.config import settings


async def verify_bot_secret(x_bot_secret: str | None = Header(default=None)):
    if not settings.bot_api_secret or x_bot_secret != settings.bot_api_secret:
        raise HTTPException(status_code=403, detail="Bot authentication failed")
