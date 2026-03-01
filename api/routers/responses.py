from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy import func
from sqlalchemy.orm import Session
import models
import schemas
from security import get_current_user
from database import get_db

router = APIRouter(
    prefix="/response",
    tags=["response"],
)
user_dependency = Depends(get_current_user)

@router.get("/", response_model=list[schemas.Response])
async def get_responses_to_vac(vac_id: int, user: schemas.ReturnLoginUser = user_dependency, db: Session = Depends(get_db)):
    db_vacancy = db.query(models.VacancyDB).filter(models.VacancyDB.id == vac_id).first()
    if db_vacancy is None:
        raise HTTPException(status_code=404,detail="Couldnt find such vacancy")
    if db_vacancy.manager_id != user.id:
        raise HTTPException(status_code=403, detail="No Permission")
    else:
        db_responses = db.query(models.ResponseDB).filter(models.ResponseDB.vacancy_id == vac_id).all()
        return db_responses

@router.get("/notifications/managers")
def get_managers_for_notifications(db: Session = Depends(get_db)):
    users = db.query(models.UserDB).all()
    
    result = []
    for user in users:
        new_count = db.query(models.ResponseDB).filter(
            models.ResponseDB.manager_id == user.id,
            models.ResponseDB.status == "N"
        ).count()
        
        result.append({
            "user_id": user.id,
            "username": user.username,
            "email": user.email,
            "new_responses_count": new_count
        })
    
    return result
    

@router.delete("/{id}",status_code=204)
async def delete_Response(id: int, db: Session = Depends(get_db),user: schemas.ReturnLoginUser = user_dependency):
    Response = db.query(models.ResponseDB).filter(models.ResponseDB.id == id).first()
    if Response is None:
        raise HTTPException(status_code=404, detail="No such Response")
    if user.id != Response.manager_id:
        raise HTTPException(status_code=403, detail="No Permission")
    else:
        db.delete(Response)
        db.commit()
        
@router.put("/{id}",response_model=schemas.Response)
async def update_Response(id: int, upVac: schemas.ResponseUpdate, db: Session = Depends(get_db),user: schemas.ReturnLoginUser = user_dependency):
    response = db.query(models.ResponseDB).filter(models.ResponseDB.id == id).first()
    if response is None:
        raise HTTPException(status_code=404, detail="No such Response")
    if user.id != response.manager_id:
        raise HTTPException(status_code=403, detail="No Permission")
    else:
        if upVac.first_name is not None:
            response.first_name = upVac.first_name
        if upVac.last_name is not None:
            response.last_name = upVac.last_name
        if upVac.email is not None:
            response.email = upVac.email
        if upVac.status is not None:
            response.status = upVac.status
        db.commit()
        db.refresh(response)
        return response

