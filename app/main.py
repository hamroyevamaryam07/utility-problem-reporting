from pathlib import Path
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.staticfiles import StaticFiles
from app.config import settings
from app.database import init_db
from app.routes import auth, reports, dashboard, bot, users

app = FastAPI(
    title=settings.app_name,
    description="Elektr, gaz va suv muammolarini boshqarish tizimi",
    version="1.0.0",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.cors_origin_list,
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)


@app.on_event("startup")
async def startup():
    Path(settings.upload_dir).mkdir(parents=True, exist_ok=True)
    await init_db()


app.include_router(auth.router)
app.include_router(reports.router)
app.include_router(dashboard.router)
app.include_router(bot.router)
app.include_router(users.router)

app.mount("/uploads", StaticFiles(directory=settings.upload_dir), name="uploads")
app.mount("/admin", StaticFiles(directory="app/admin", html=True), name="admin")


@app.get("/")
async def home():
    return {"message": "Utility Problem Reporting API ishlayapti", "docs": "/docs", "admin": "/admin"}


@app.get("/api/v1/health")
async def health():
    return {"status": "healthy", "service": "utility-reporting"}
