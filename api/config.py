from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    database_url: str
    rabbitmq_url: str = "localhost"
    secret_key: str = "1"
    algorithm: str = "HS256"
    access_token_expire_minutes: int = 30
    class Config:
        env_file = ".env"

NEW="N"
SEEN="S"
NOTSEEN="NS"

OPEN="O"
CLOSED="C"

settings = Settings()