from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Utility Problem Reporting"
    debug: bool = True
    secret_key: str = "CHANGE_ME"
    database_url: str = "sqlite+aiosqlite:///./utility.db"
    access_token_expire_minutes: int = 1440
    bot_token: str = ""
    bot_api_secret: str = "CHANGE_ME_BOT_SECRET"
    upload_dir: str = "uploads"
    max_upload_mb: int = 8
    cors_origins: str = "http://127.0.0.1:8000,http://localhost:8000"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore", case_sensitive=False)

    @property
    def cors_origin_list(self) -> list[str]:
        return [x.strip() for x in self.cors_origins.split(",") if x.strip()]


settings = Settings()
