from pydantic import BaseModel
from datetime import datetime


class ReportOut(BaseModel):
    id: str
    file_name: str
    created_at: datetime