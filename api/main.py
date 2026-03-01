from fastapi import FastAPI
from database import engine, Base
from routers import auth, vacancies, responses


app = FastAPI()
Base.metadata.create_all(bind=engine)

app.include_router(auth.router)
app.include_router(vacancies.router)
app.include_router(responses.router)

@app.get("/")
async def root():
    return {"message": "Hello World"}


