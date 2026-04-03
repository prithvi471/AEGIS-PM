import logging
import httpx
from app.config import settings

logger = logging.getLogger(__name__)

class SlackService:
    def __init__(self):
        self.webhook_url = settings.SLACK_WEBHOOK_URL

    async def send_stale_alert(self, task_key: str) -> bool:
        message = {
            "text": f":warning: Task *{task_key}* is stale. Please take action."
        }
        try:
            async with httpx.AsyncClient() as client:
                r = await client.post(
                    self.webhook_url,
                    json=message,
                    timeout=10,
                )
                r.raise_for_status()
                logger.info(f"Slack notified for {task_key}")
                return True
        except httpx.HTTPError as e:
            logger.error(f"Slack HTTP error: {e}")
            return False
        except Exception as e:
            logger.error(f"Slack send failed: {e}")
            return False