import os

from pydantic import BaseModel


class Settings(BaseModel):
    app_name: str = "Agentic Blog API"
    env: str = os.getenv("ENV", "dev")
    database_url: str = os.getenv(
        "DATABASE_URL",
        "postgresql+psycopg://postgres:postgres@db:5432/agentic"
    )
    openai_api_key: str | None = os.getenv("OPENAI_API_KEY")


settings = Settings()
