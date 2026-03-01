from pydantic import BaseModel
from typing import Optional

class User(BaseModel):
    id: int
    username: str
    email: str
    hashed_password: str

class UserCreate(BaseModel):
    email: str
    username: str
    password: str

class ReturnLoginUser(BaseModel):
    id: int
    email: str
    username: str

class LoginUser(BaseModel):
    username: str
    password: str

class Vacancy(BaseModel):
    id: int
    title: str
    description: Optional[str] = None
    email_contact: str
    manager_id: int
    status: str

class VacancyCreate(BaseModel):
    title: str
    description: Optional[str] = None
    email_contact: str

class VacancyUpdate(BaseModel):
    title: Optional[str] = None
    description: Optional[str] = None
    email_contact: Optional[str] = None
    status: Optional[str] = None

class Response(BaseModel):
    id: int
    first_name: str
    last_name: str
    email: str
    vacancy_id: int
    status: str

class ResponseCreate(BaseModel):
    first_name: str
    last_name: str
    email: str
    vacancy_id: int

class ResponseUpdate(BaseModel):
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    email: Optional[str] = None
    status: Optional[str] = None

class Token(BaseModel):
    access_token: str
    token_type: str

class LoginRequest(BaseModel):
    username: str
    password: str