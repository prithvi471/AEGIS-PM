import asyncio
import logging
from app.agents.monitor import MonitorAgent
from app.agents.communicator import CommunicatorAgent

logger = logging.getLogger(__name__)

async def start_all_agents():
    logger.info("Starting all agents...")
    monitor = MonitorAgent()
    communicator = CommunicatorAgent()

    asyncio.create_task(monitor.run())
    asyncio.create_task(communicator.run())

    logger.info("Monitor + Communicator agents running.")