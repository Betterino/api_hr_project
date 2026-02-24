import pika
import json
from sqlalchemy.orm import Session
from database import SessionLocal
import models

def callback(ch, method, properties, body):
    try:
        data = json.loads(body)
        db = SessionLocal()
        try:
            response = models.ResponseDB(
                vacancy_id=data['vacancy_id'],
                first_name=data['first_name'],
                last_name=data['last_name'],
                email=data['email'],
                manager_id=db.query(models.VacancyDB).filter(models.VacancyDB.id == data['vacancy_id']).first().manager_id
            )
            db.add(response)
            db.commit()
        finally:
            db.close()
    except Exception as e:
        print(f" [!] Ошибка: {e}")

def main():
    connection = pika.BlockingConnection(
        pika.ConnectionParameters('localhost')
    )
    channel = connection.channel()
    channel.queue_declare(queue='responses', durable=True)
    channel.basic_consume(
        queue='responses',
        on_message_callback=callback,
        auto_ack=True
    )
    channel.start_consuming()

if __name__ == "__main__":
    main()