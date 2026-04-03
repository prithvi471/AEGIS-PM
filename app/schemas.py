from pydantic import BaseModel
from datetime import datetime

class AlertOut(BaseModel):
    id: int
    task_key: str
    assignee: str
    detected_at: datetime
    status: str

    model_config = {"from_attributes": True}