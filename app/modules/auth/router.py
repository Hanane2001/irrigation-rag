from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.modules.auth.schemas import UserRegister, UserLogin, UserResponse, TokenResponse
from app.modules.auth.service import register_user, login_user

router = APIRouter(prefix="/auth", tags=["Authentication"],)

@router.post("/register", response_model=UserResponse, status_code=status.HTTP_201_CREATED,)
def register(user_data: UserRegister, db: Session = Depends(get_db),):
    try:
        user = register_user(db=db, email=user_data.email, password=user_data.password,)
        return user
    except ValueError as error:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(error),)

@router.post("/login", response_model=TokenResponse,)
def login(user_data: UserLogin, db: Session = Depends(get_db),):
    token = login_user(db=db, email=user_data.email, password=user_data.password,)
    if not token:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password.", headers={"WWW-Authenticate": "Bearer"},)
    return token