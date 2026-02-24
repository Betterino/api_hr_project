from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
import models
import schemas
from security import get_current_user
from database import get_db

router = APIRouter(
    prefix="/vacancies",
    tags=["vacancies"],
)

user_dependency = Depends(get_current_user)

@router.get("/", response_model=list[schemas.Vacancy])
async def get_vacancies(user: schemas.ReturnLoginUser = user_dependency, db: Session = Depends(get_db)):
    if user is None:
        raise HTTPException(status_code=401, detail="Incorrect username or password")
    db_vacancies = db.query(models.VacancyDB).filter(models.VacancyDB.manager_id == user.id).all()
    return db_vacancies

@router.post("/", response_model=schemas.Vacancy)
async def create_vacancy(vac: schemas.VacancyCreate,db: Session = Depends(get_db),user: schemas.ReturnLoginUser = user_dependency):
    db_vac = models.VacancyDB(title = vac.title, email_contact = vac.email_contact,manager_id = user.id,description = vac.description)
    db.add(db_vac)
    db.commit()
    db.refresh(db_vac)
    return db_vac

@router.delete("/{id}",status_code=204)
async def delete_vacancy(id: int, db: Session = Depends(get_db),user: schemas.ReturnLoginUser = user_dependency):
    vacancy = db.query(models.VacancyDB).filter(models.VacancyDB.id == id).first()
    if vacancy is None:
        raise HTTPException(status_code=404, detail="No such vacancy")
    if user.id != vacancy.manager_id:
        raise HTTPException(status_code=403, detail="No Permission")
    else:
        db.delete(vacancy)
        db.commit()

@router.put("/{id}",response_model=schemas.Vacancy)
async def update_vacancy(id: int,upVac: schemas.VacancyUpdate, db: Session = Depends(get_db),user: schemas.ReturnLoginUser = user_dependency):
    vacancy = db.query(models.VacancyDB).filter(models.VacancyDB.id == id).first()
    if vacancy is None:
        raise HTTPException(status_code=404, detail="No such vacancy")
    if user.id != vacancy.manager_id:
        raise HTTPException(status_code=403, detail="No Permission")
    else:
        if upVac.title is not None:
            vacancy.title = upVac.title
        if upVac.email_contact is not None:
            vacancy.email_contact = upVac.email_contact
        if upVac.description is not None:
            vacancy.description = upVac.description
        if upVac.status is not None:
            vacancy.status = upVac.status
        db.commit()
        db.refresh(vacancy)
        return vacancy

