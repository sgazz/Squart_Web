"""
Configuration settings for SquartThree backend
"""

from pydantic_settings import BaseSettings
from typing import List
import os


class Settings(BaseSettings):
    """Application settings"""
    
    # Application
    APP_NAME: str = "SquartThree"
    VERSION: str = "1.0.0"
    ENVIRONMENT: str = "development"
    DEBUG: bool = True
    
    # Database
    DATABASE_URL: str = "postgresql://squart_user:squart_password@localhost:5432/squart_db"
    
    # Redis
    REDIS_URL: str = "redis://localhost:6379"
    
    # Security
    SECRET_KEY: str = "your-secret-key-change-in-production"
    ALGORITHM: str = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES: int = 15
    REFRESH_TOKEN_EXPIRE_DAYS: int = 7
    
    # CORS
    ALLOWED_ORIGINS: List[str] = [
        "http://localhost:3000",
        "http://localhost:3001",
        "http://127.0.0.1:3000",
        "http://127.0.0.1:3001"
    ]
    
    # Game settings
    MAX_BOARD_SIZE: int = 20
    MIN_BOARD_SIZE: int = 5
    DEFAULT_BOARD_SIZE: int = 7
    MAX_ROOM_PLAYERS: int = 2
    MAX_SPECTATORS: int = 10
    
    # Rate limiting
    RATE_LIMIT_MOVES_PER_MINUTE: int = 10
    RATE_LIMIT_LOGIN_ATTEMPTS: int = 5
    RATE_LIMIT_ROOM_CREATIONS: int = 3
    
    # AI settings
    AI_THINKING_TIME_MS: int = 1000
    AI_MAX_DEPTH: int = 6
    
    class Config:
        env_file = ".env"
        case_sensitive = True


# Global settings instance
settings = Settings()
