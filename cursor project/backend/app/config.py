from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    app_name: str = "Agentic AI Interview Evaluation System"

    # Database
    database_url: str = "postgresql+psycopg2://ai_interview_user:change_me@db:5432/ai_interview"

    # Auth
    jwt_secret: str = "change_this_secret"
    jwt_algorithm: str = "HS256"
    access_token_expire_minutes: int = 120

    # AI
    ai_api_key: str | None = None
    ai_api_base_url: str = "https://api.openai.com/v1"
    ai_model_name: str = "gpt-4.1-mini"

    # Crypto
    encryption_key: str | None = None  # base64/hex encoded key for resume/audio encryption

    class Config:
        env_prefix = ""
        env_file = ".env"


settings = Settings()

