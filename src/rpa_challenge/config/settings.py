
from functools import lru_cache
from pathlib import Path
from typing import Literal

from pydantic import Field
from pydantic_settings import BaseSettings, SettingsConfigDict


# Find the project root directory.
# settings.py -> config -> rpa_challenge -> src -> project root
PROJECT_ROOT = Path(__file__).resolve().parents[3]

ENV_FILE = Path(__file__).resolve().parent / ".env"


class Settings(BaseSettings):

    # Application settings
    app_name: str = "RPA Challenge Automation"
    app_env: str = "development"

    # Website settings
    base_url: str = "https://rpachallenge.com/"

    # Browser settings
    browser: Literal["chromium", "firefox", "webkit"] = "chromium"
    headless: bool = False

    # Timeout settings
    default_timeout: int = Field(default=15000, gt=0)
    navigation_timeout: int = Field(default=30000, gt=0)

    # Logging settings
    log_level: Literal[
        "DEBUG", "INFO", "WARNING", "ERROR", "CRITICAL"
    ] = "INFO"

    # Evidence settings
    screenshot_on_failure: bool = True
    trace_on_failure: bool = True

    # Pydantic configuration
    model_config = SettingsConfigDict(
        env_file=ENV_FILE,
        env_file_encoding="utf-8",
        case_sensitive=False,
        extra="ignore"
    )


    log_file: str = "logs/automation.log"

    log_backup_count: int = 5


@lru_cache
def get_settings() -> Settings:

    return Settings()
