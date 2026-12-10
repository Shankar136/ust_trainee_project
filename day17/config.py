"""Application configuration."""

import os
import secrets
from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY") or secrets.token_hex(32)


class DevelopmentConfig(Config):
    DEBUG = True
    DATABASE_URL = os.getenv("DATABASE_URL", "sqlite:///dev.db")


class TestConfig(Config):
    TESTING = True
    DATABASE_URL = "sqlite:///:memory:"


class ProductionConfig(Config):
    DEBUG = False

    @property
    def DATABASE_URL(self):
        return os.environ["DATABASE_URL"]


# Reflection:
# Development can use default settings, but production
# must fail immediately if required configuration is missing.