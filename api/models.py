from sqlalchemy import Boolean, Column, ForeignKey,Integer,String
from database import Base
from config import OPEN,NEW


class UserDB(Base):
    __tablename__ = 'Users'

    id = Column(Integer,primary_key=True, index=True)
    username = Column(String)
    email = Column(String)
    hashed_password = Column(String)

class VacancyDB(Base):
    __tablename__ = 'Vacancies'

    id = Column(Integer,primary_key=True, index=True)
    title = Column(String)
    email_contact = Column(String)
    description = Column(String, nullable=True)
    manager_id = Column(Integer, ForeignKey("Users.id"))
    status = Column(String, default=OPEN)


class ResponseDB(Base):
    __tablename__ = 'Responses'

    id = Column(Integer,primary_key=True, index=True)
    vacancy_id = Column(Integer, ForeignKey("Vacancies.id"))
    manager_id = Column(Integer, ForeignKey("Users.id"))
    first_name = Column(String)
    last_name = Column(String)
    email = Column(String)
    status = Column(String,default=NEW)

