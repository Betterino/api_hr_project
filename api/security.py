from fastapi import Depends, HTTPException
from fastapi.security import  OAuth2PasswordBearer
from datetime import timedelta,datetime
from typing import Annotated
from jose import jwt, JWTError
from passlib.handlers.pbkdf2 import pbkdf2_sha256
from sqlalchemy.orm import Session

from config import settings
from models import UserDB
import models
from database import get_db

SECRET_KEY = settings.secret_key
ALGORITHM = settings.algorithm
ACCESS_TOKEN_EXPIRE_MINUTES = settings.access_token_expire_minutes




oauth2_bearer =  OAuth2PasswordBearer(tokenUrl="auth/token")


def hash_password(password: str) -> str:
    return pbkdf2_sha256.hash(password)

def verify_password(plain_password: str, hashed_password: str) -> bool:
    return pbkdf2_sha256.verify(plain_password, hashed_password)

def create_access_token(user: UserDB):
    encode = {'usr':user.username,'id':user.id}
    expire = datetime.now() + timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
    encode.update({'exp':expire})
    return jwt.encode(encode, SECRET_KEY, algorithm=ALGORITHM)

def get_current_user(token: Annotated[str, Depends(oauth2_bearer)], db: Session = Depends(get_db)):
    try:
        payload = jwt.decode(token, SECRET_KEY, algorithms=ALGORITHM)
        username: str = payload['usr']
        user_id: int = payload['id']
        if username is None or user_id is None:
            raise HTTPException(status_code=401, detail="Could not validate credentials")
        
        user = db.query(models.UserDB).filter(models.UserDB.id == int(user_id)).first()
    
        if user is None:
            raise HTTPException(status_code=401, detail="Could not validate credentials")
        return user
    except JWTError:
        raise HTTPException(status_code=401, detail="Could not validate credentials")

def authenticate_user(username: str, password: str, db: Session = Depends(get_db)):
    user = db.query(models.UserDB).filter(models.UserDB.username == username).first()
    if not user:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    if not verify_password(password, user.hashed_password):
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    return user