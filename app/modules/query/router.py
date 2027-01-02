from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.database.models import User, QueryHistory
from app.core.dependencies import get_current_user
from app.modules.query.schemas import QueryRequest, QueryResponse
from app.modules.rag.chain import answer_question

router = APIRouter(prefix="/query", tags=["Query"],)

@router.post("/", response_model=QueryResponse)
def create_query(request: QueryRequest, db: Session = Depends(get_db), current_user: User = Depends(get_current_user),):
    try:
        result = answer_question(request.question)
        query = QueryHistory(user_id=current_user.id, question=request.question, answer=result["answer"],)
        db.add(query)
        db.commit()
        return QueryResponse(question=request.question, answer=result["answer"], sources=result["sources"],)
    except ValueError as error:
        db.rollback()
        raise HTTPException(status_code=400, detail=str(error),)
    except Exception as error:
        db.rollback()
        raise HTTPException(status_code=500, detail="An error occurred while processing your question.",) from error