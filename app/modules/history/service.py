from sqlalchemy.orm import Session
from app.database.models import QueryHistory

def get_user_history(db: Session, user_id: int):
    return (db.query(QueryHistory).filter(QueryHistory.user_id == user_id).order_by(QueryHistory.created_at.desc()).all())

def get_history_by_id(db: Session, user_id: int, query_id: int):
    return (db.query(QueryHistory).filter(QueryHistory.id == query_id, QueryHistory.user_id == user_id,).first())