from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.database.models import User
from app.core.dependencies import get_current_user
from app.modules.history.schemas import HistoryResponse
from app.modules.history.service import get_user_history, get_history_by_id

router = APIRouter(prefix="/history", tags=["History"])

@router.get("/", response_model=list[HistoryResponse])
def read_history(db: Session = Depends(get_db), current_user: User = Depends(get_current_user),):
    return get_user_history(db=db, user_id=current_user.id)

@router.get("/{query_id}", response_model=HistoryResponse)
def read_history_item(query_id: int, db: Session = Depends(get_db), current_user: User = Depends(get_current_user),):
    query = get_history_by_id(db=db, user_id=current_user.id, query_id=query_id,)
    if query is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Query history not found.",)
    return query