import os

class Settings:
    APP_NAME = "OpenFirstAid Cloud"
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://openfirstaid:openfirstaid123@db:5432/openfirstaid")
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret")
    API_PREFIX = "/api"
    ACCESS_TOKEN_EXPIRE_MINUTES = int(os.getenv("ACCESS_TOKEN_EXPIRE_MINUTES", "60"))
    FRONTEND_ORIGIN = os.getenv("FRONTEND_ORIGIN", "http://localhost:5173")

settings = Settings()
