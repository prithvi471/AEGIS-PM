import logging
from sqlalchemy.ext.asyncio import AsyncSession
from sqlalchemy import select
from app.models import Alert

logger = logging.getLogger(__name__)

async def create_alert(db: AsyncSession, task_key: str, assignee: str) -> Alert:
    alert = Alert(task_key=task_key, assignee=assignee)
    db.add(alert)
    await db.commit()
    await db.refresh(alert)
    logger.info(f"Alert created: {task_key} → {assignee}")
    return alert

async def get_pending_alerts(db: AsyncSession) -> list[Alert]:
    result = await db.execute(
        select(Alert).where(Alert.status == "pending")
    )
    return result.scalars().all()

async def get_all_task_keys(db: AsyncSession) -> set[str]:  # ← NEW
    result = await db.execute(select(Alert.task_key))
    return set(result.scalars().all())

async def update_alert_status(db: AsyncSession, alert_id: int, status: str) -> Alert | None:
    result = await db.execute(
        select(Alert).where(Alert.id == alert_id)
    )
    alert = result.scalar_one_or_none()
    if alert:
        alert.status = status
        await db.commit()
        await db.refresh(alert)
        logger.info(f"Alert {alert_id} → {status}")
    return alert
async def get_alerts_by_status(db: AsyncSession, status: str) -> list[Alert]:
    result = await db.execute(
        select(Alert).where(Alert.status == status)
    )
    return result.scalars().all()
async def get_alerts_by_status(db: AsyncSession, status: str) -> list[Alert]:
    result = await db.execute(
        select(Alert).where(Alert.status == status)
    )
    return result.scalars().all()