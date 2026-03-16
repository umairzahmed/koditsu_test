from pydantic import BaseSettings


class Settings(BaseSettings):
    mongodb_url: str = "mongodb://localhost:27017"
    db_name: str

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
