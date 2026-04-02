import os

class Settings:
    APP_NAME = "OpenFirstAid Cloud"
    DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://openfirstaid:openfirstaid123@db:5432/openfirstaid")
    SECRET_KEY = os.getenv("SECRET_KEY", "change-this-secret")
    API_PREFIX = "/api"

settings = Settings()
