# configuaration of app 


from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Todo API"
    app_desc: str = "A simple Todo REST API built with FastAPI and SQLAlchemy"
    app_version: str = "1.0.0"

    database_url: str = "sqlite:///./todos.db"  # database connection string from env file

    model_config = SettingsConfigDict(env_file=".env", env_file_encoding="utf-8")


settings = Settings()