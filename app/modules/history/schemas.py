from pydantic import BaseModel
from datetime import datetime

class HistoryResponse(BaseModel):
    id: int
    question: str
    answer: str
    created_at: datetime
    model_config = {"from_attributes": True}