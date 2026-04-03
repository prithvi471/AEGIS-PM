from fastapi import APIRouter, Depends
from sqlalchemy.ext.asyncio import AsyncSession
from app.database import get_db
from app import crud
from app.models import Alert
from sqlalchemy import select
from sqlalchemy import select, func
from app.models import Alert


router = APIRouter()


@router.get("/alerts")
async def get_alerts(db: AsyncSession = Depends(get_db)):
    return await crud.get_pending_alerts(db)


@router.post("/alerts/{alert_id}/approve")
async def approve_alert(alert_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.update_alert_status(db, alert_id, "approved")


@router.post("/alerts/{alert_id}/dismiss")
async def dismiss_alert(alert_id: int, db: AsyncSession = Depends(get_db)):
    return await crud.update_alert_status(db, alert_id, "dismissed")

@router.get("/alerts/stats")
async def get_stats(db: AsyncSession = Depends(get_db)):
    from sqlalchemy import func
    result = await db.execute(
        select(Alert.status, func.count(Alert.id))
        .group_by(Alert.status)
    )
    rows = result.all()
    return {status: count for status, count in rows}
@router.get("/alerts/stats")
async def get_stats(db: AsyncSession = Depends(get_db)):
    result = await db.execute(
        select(Alert.status, func.count(Alert.id))
        .group_by(Alert.status)
    )
    rows = result.all()
    return {status: count for status, count in rows}

@router.post("/alerts/seed")
async def seed_alerts(db: AsyncSession = Depends(get_db)):
    test_alerts = [
        {"task_key": "PROJ-101", "assignee": "John Doe"},
        {"task_key": "PROJ-102", "assignee": "Jane Smith"},
        {"task_key": "PROJ-103", "assignee": "Alex Kumar"},
    ]
    for a in test_alerts:
        existing = await crud.get_all_task_keys(db)
        if a["task_key"] not in existing:
            await crud.create_alert(db, task_key=a["task_key"], assignee=a["assignee"])
    return {"message": "Seeded successfully"}