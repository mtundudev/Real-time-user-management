from pydantic_settings import BaseSettings,SettingsConfigDict


class Settings(BaseSettings):
    APP_NAME:str
    APP_DESCRIPTION:str
    DATABASE_URL:str
    EXPIRE_ACCESS_TOKEN:int
    SECRET_KEY:str
    ALGORITHM:str
    ADMIN_PASSWORD:str



    model_config=SettingsConfigDict(
        env_file=".env",
        env_file_encoding="utf-8",
        extra="ignore"
    )

settings=Settings()

