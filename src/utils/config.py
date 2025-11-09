from pydantic import BaseSettings


class Settings(BaseSettings):
    MONGO_URI: str
    API_KEY: str
    ENV: str = "production"

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"


settings = Settings()