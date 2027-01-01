from fastapi import APIRouter, HTTPException
from app.modules.query.schemas import QueryRequest, QueryResponse
from app.modules.rag.chain import answer_question

router = APIRouter(prefix="/query", tags=["Query"],)

@router.post("/", response_model=QueryResponse)
def create_query(request: QueryRequest):
    try:
        result = answer_question(request.question)
        return QueryResponse(question=request.question, answer=result["answer"], sources=result["sources"],)
    except ValueError as error:
        raise HTTPException(status_code=400, detail=str(error),)

    except Exception as error:
        raise HTTPException(status_code=500, detail="An error occurred while processing your question.",) from error