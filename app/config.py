from pydantic_settings import BaseSettings
from pydantic import ConfigDict
import os

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
ENV_PATH = os.path.join(BASE_DIR, "..", ".env")

class Settings(BaseSettings):
    model_config = ConfigDict(env_file=ENV_PATH, env_file_encoding="utf-8")

    DATABASE_URL: str
    POLL_INTERVAL: int
    STALE_DAYS: int

    JIRA_BASE_URL: str
    JIRA_EMAIL: str
    JIRA_API_TOKEN: str
    JIRA_PROJECT_KEY: str

    SLACK_WEBHOOK_URL: str

settings = Settings()