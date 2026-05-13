from pydantic_settings import BaseSettings, SettingsConfigDict

class Settings(BaseSettings):
    PROJECT_NAME: str = "IMAYKANA"
    
    # Database
    DATABASE_URL: str
    
    # Supabase / S3 Storage
    S3_NAME: str = "imagenes"
    S3_ACCESS_KEY_ID: str | None = None
    S3_SECRET_ACCESS_KEY: str | None = None
    S3_ENDPOINT_URL: str | None = None
    S3_REGION: str = "us-east-1"
    
    # Supabase General
    SUPABASE_PROJECT_URL: str | None = None
    SUPABASE_ANON_PUBLIC_KEY: str | None = None
    SUPABASE_SERVICE_ROLE_KEY: str | None = None
    
    model_config = SettingsConfigDict(
        env_file=".env", 
        env_file_encoding="utf-8", 
        extra="ignore"
    )

settings = Settings()
