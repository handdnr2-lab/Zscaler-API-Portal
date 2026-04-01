from pydantic_settings import BaseSettings, SettingsConfigDict


class Settings(BaseSettings):
    app_name: str = "Zscaler Portal"
    app_env: str = "production"
    database_url: str
    portal_admin_username: str = "admin"
    portal_admin_password: str = "admin123!"

    model_config = SettingsConfigDict(env_file=".env", extra="ignore")


settings = Settings()
