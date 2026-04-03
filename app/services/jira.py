import logging
from app.config import settings

logger = logging.getLogger(__name__)

class JiraService:
    def __init__(self):
        self.project_key = settings.JIRA_PROJECT_KEY

    async def get_stale_in_progress_issues(self) -> list[dict]:
        logger.info("Fetching stale issues (mock mode)...")
        return [
            {
                "key": "KAN-21",
                "fields": {
                    "summary": "Implement login page",
                    "assignee": {"displayName": "Prithvi Tomar"},
                    "status": {"name": "In Progress"},
                    "updated": "2026-03-28T10:00:00"
                }
            },
            {
                "key": "KAN-22",
                "fields": {
                    "summary": "Fix payment gateway bug",
                    "assignee": {"displayName": "Naman Tyagi"},
                    "status": {"name": "In Progress"},
                    "updated": "2026-03-27T14:00:00"
                }
            },
            {
                "key": "KAN-23",
                "fields": {
                    "summary": "Write unit tests",
                    "assignee": {"displayName": "Pranav bisht"},
                    "status": {"name": "In Progress"},
                    "updated": "2026-03-26T09:00:00"
                }
            }
        ]