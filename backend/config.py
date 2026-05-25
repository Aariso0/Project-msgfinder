"""Backend configuration."""

from functools import lru_cache
from pathlib import Path

from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_env: str = "local"
    backend_host: str = "127.0.0.1"
    backend_port: int = 8000
    redis_url: str = "redis://localhost:6379/0"
    sqlite_path: Path = Path("data/sqlite/msgfinder.db")
    model_dir: Path = Path("neural_network/models")

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


@lru_cache
def get_settings() -> Settings:
    return Settings()

