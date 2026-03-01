from fastapi import APIRouter, Depends, HTTPException, status
from fastapi.security import OAuth2PasswordRequestForm
from typing import Annotated
from sqlalchemy.orm import Session
import models
import schemas
from security import hash_password, create_access_token, get_current_user, verify_password
from database import get_db

router = APIRouter(
    prefix="/auth",
    tags=["auth"],
)

user_dependency = Annotated[dict,Depends(get_current_user)]

@router.post("/register", response_model=schemas.ReturnLoginUser)
async def register(user: schemas.UserCreate, db: Session = Depends(get_db)):
    if check_user_in_db(user,db):
        db_user = models.UserDB(
            username=user.username,
            email=user.email,
            hashed_password=hash_password(user.password)
        )
        db.add(db_user)
        db.commit()
        db.refresh(db_user)
        return db_user
    else:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail="This username or email is already taken")

def check_user_in_db(user: schemas.UserCreate,db: Session):
    db_user_name = db.query(models.UserDB).filter(models.UserDB.username == user.username).first()
    db_user_email = db.query(models.UserDB).filter(models.UserDB.email == user.email).first()
    if not db_user_name and not db_user_email:
        return True
    else: 
        return False

@router.post("/token", response_model=schemas.Token)
def login_oauth2(
    form_data: Annotated[OAuth2PasswordRequestForm, Depends()],
    db: Session = Depends(get_db)
):
    user = db.query(models.UserDB).filter(
        models.UserDB.username == form_data.username
    ).first()
    if not user or not verify_password(form_data.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect username or password",
            headers={"WWW-Authenticate": "Bearer"},
        )
    access_token = create_access_token(user)
    return {"access_token": access_token, "token_type": "bearer"}

@router.post("/login", response_model=schemas.Token)
def login_json(
    credentials: schemas.LoginRequest, 
    db: Session = Depends(get_db)
):
    user = db.query(models.UserDB).filter(
        models.UserDB.username == credentials.username
    ).first()
    if not user or not verify_password(credentials.password, user.hashed_password):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Incorrect credentials"
        )

    access_token = create_access_token(user)
    return {"access_token": access_token, "token_type": "bearer"}

@router.get("/me", response_model=schemas.User)
def get_me(
    current_user: models.UserDB = Depends(get_current_user) 
):
    return current_user