import asyncio
import logging
from app.services.jira import JiraService
from app.database import AsyncSessionLocal
from app import crud

logger = logging.getLogger(__name__)

class MonitorAgent:
    def __init__(self):
        self.jira = JiraService()
        self.poll_interval = 300  # 5 minutes

    async def run(self):
        logger.info("Monitor agent started.")
        while True:
            try:
                await self._check_stale_issues()
            except Exception as e:
                logger.error(f"Monitor agent error: {e}")
            await asyncio.sleep(self.poll_interval)

    async def _check_stale_issues(self):
        issues = await self.jira.get_stale_in_progress_issues()
        logger.info(f"Fetched {len(issues)} stale issues from Jira.")

        async with AsyncSessionLocal() as db:
            existing_keys = await crud.get_all_task_keys(db)

            for issue in issues:
                task_key = issue.get("key")
                assignee_data = issue.get("fields", {}).get("assignee") or {}
                assignee = assignee_data.get("displayName", "Unassigned")

                if task_key and task_key not in existing_keys:
                    await crud.create_alert(db, task_key=task_key, assignee=assignee)
                    logger.info(f"Alert created for {task_key} → {assignee}")
                else:
                    logger.debug(f"Skipping duplicate: {task_key}")