from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from sqlalchemy.orm import Session
from app.database.connection import get_db
from app.database.models import User
from app.core.dependencies import get_current_user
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
def login(form_data: OAuth2PasswordRequestForm = Depends(), db: Session = Depends(get_db),):
    token = login_user(db=db, email=form_data.username, password=form_data.password,)
    if not token:
        raise HTTPException( status_code=status.HTTP_401_UNAUTHORIZED, detail="Incorrect email or password.", headers={"WWW-Authenticate": "Bearer"},)
    return token

@router.get("/me", response_model=UserResponse,)
def get_me(current_user: User = Depends(get_current_user),):
    return current_user
