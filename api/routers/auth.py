from fastapi import APIRouter, Depends, HTTPException
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from sqlalchemy.orm import Session
import models
import schemas
from security import hash_password, create_access_token,get_current_user, authenticate_user
from database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

user_dependency = Annotated[dict,Depends(get_current_user)]

@router.post("/register", response_model=schemas.ReturnLoginUser)
async def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    db_user = models.UserDB(
        username=user.username,
        email=user.email,
        hashed_password=hash_password(user.password)
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

@router.get("/login")
async def user(user: user_dependency):
    if user is None:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    return {'user': user}



@router.post("/token", response_model=schemas.Token)
async def login_for_token(data: Annotated[OAuth2PasswordRequestForm,Depends()], db: Session = Depends(get_db)):
    user = authenticate_user(data.username, data.password, db)
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    token = create_access_token(user)
    return {'access_token':token,'token_type':'bearer'}

