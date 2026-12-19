# this file reads the app's settings from the environment / .env,
# checks them, and refuses to start if something is wrong.

from functools import lru_cache  # remember a function's result (cache)
from pathlib import Path
from typing import Literal

from pydantic import SecretStr
from pydantic_settings import BaseSettings, SettingsConfigDict

REPO_ROOT = Path(__file__).resolve().parents[3]


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_prefix="LETTERLEDGER_",
        env_file=REPO_ROOT / ".env",
        extra="ignore",
    )

    app_name: str = "Letter & Ledger"
    environment: Literal["development", "test", "production"] = "development"
    log_level: str = "INFO"
    database_url: SecretStr


@lru_cache
def get_settings() -> Settings:
    return Settings()  # type: ignore[call-arg]
