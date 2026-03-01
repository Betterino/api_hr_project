from fastapi import FastAPI, Header, HTTPException, status
from pydantic import BaseModel
import pika
import json
from config import settings

app = FastAPI()

class ResponseData(BaseModel):
    vacancy_id: int
    first_name: str
    last_name: str
    email: str

@app.post("/webhook/hh")
async def recive_hh_response(data: ResponseData,x_api_key: str = Header(None)):
    if x_api_key != settings.hh_api_key:
        raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="Invalid API key"
        )
    
    connection = pika.BlockingConnection(
    pika.ConnectionParameters(settings.rabbitmq_url)
    )
    
    channel = connection.channel()
    
    message = json.dumps({
        "vacancy_id": data.vacancy_id,
        "first_name": data.first_name,
        "last_name": data.last_name,
        "email": data.email
    })
    channel.basic_publish(
        exchange='',
        routing_key='responses',
        body=message
    )
    connection.close()
    return {
        "status": "success",
        "message": "Response recived successfully"
    }

@app.get("/")
async def root():
    return {"Hello": "World"}