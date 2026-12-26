from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    app_env: str = "development"
    database_url: str = "sqlite:///./devinsight.db"
    access_token_minutes: int = 120
    secret_key: str = "dev-secret-key-change-me-in-production-0123456789"
    model_path: str = "ml/issue_classifier.joblib"
    model_config = SettingsConfigDict(env_file=".env", extra="ignore")

def get_settings() -> Settings:
    return Settings()
