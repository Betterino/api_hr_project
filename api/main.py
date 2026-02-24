from fastapi import FastAPI, Depends, HTTPException
from database import engine, Base
from fastapi.middleware.cors import CORSMiddleware
from routers import auth, vacancies, responses



app = FastAPI()
Base.metadata.create_all(bind=engine)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)
app.include_router(auth.router)
app.include_router(vacancies.router)
app.include_router(responses.router)
task_id_counter = 1




@app.get("/")
async def root():
    return {"message": "Hello World"}


