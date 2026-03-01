from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    hh_api_key: str = "secret"
    rabbitmq_url: str = "amqp://guest:guest@localhost:5672/"
    
    class Config:
        env_file = ".env"

settings = Settings()