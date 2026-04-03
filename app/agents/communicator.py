import asyncio
import logging
from app.services.slack import SlackService
from app.database import AsyncSessionLocal
from app import crud

logger = logging.getLogger(__name__)

class CommunicatorAgent:
    def __init__(self):
        self.slack = SlackService()
        self.poll_interval = 30  # check every 30s for approved alerts

    async def run(self):
        logger.info("Communicator agent started.")
        while True:
            try:
                await self._process_approved_alerts()
            except Exception as e:
                logger.error(f"Communicator agent error: {e}")
            await asyncio.sleep(self.poll_interval)

    async def _process_approved_alerts(self):
        async with AsyncSessionLocal() as db:
            alerts = await crud.get_alerts_by_status(db, status="approved")

            for alert in alerts:
                success = await self.slack.send_stale_alert(alert.task_key)
                if success:
                    await crud.update_alert_status(db, alert.id, "notified")
                    logger.info(f"Alert {alert.id} → notified via Slack")
                else:
                    logger.warning(f"Failed to notify Slack for alert {alert.id}")