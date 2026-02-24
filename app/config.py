# app/config.py
import os

class Settings:
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"

settings = Settings()