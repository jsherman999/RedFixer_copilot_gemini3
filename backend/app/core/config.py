from pydantic_settings import BaseSettings

class Settings(BaseSettings):
    PROJECT_NAME: str = "RedFixer"
    API_V1_STR: str = "/api/v1"
    REDHAT_API_BASE_URL: str = "https://access.redhat.com/hydra/rest/securitydata"
    OPENAI_API_KEY: str = "sk-..."  # Placeholder, should be env var

    class Config:
        env_file = ".env"

settings = Settings()
