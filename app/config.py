from pydantic_settings import BaseSettings, SettingsConfigDict


class BaseConfig(BaseSettings):
    model_config = SettingsConfigDict()


class ProjectSettings(BaseConfig):
    PROJECT_NAME: str = "LinksShortener"
    VERSION: str = "0.0.0"
    DEBUG: bool = True


class DBSettings(BaseConfig):
    DB_USER: str = "admin"
    DB_PASSWORD: str = "admin"
    DB_NAME: str = "db"
    DB_HOST: str = "postgres"

    @property
    def DATABASE_URL(self) -> str:
        return f"postgresql+asyncpg://{self.DB_USER}:{self.DB_PASSWORD}@{self.DB_HOST}:5432/{self.DB_NAME}"


class Settings(BaseConfig):
    project: ProjectSettings = ProjectSettings()  # type: ignore
    db: DBSettings = DBSettings()  # type: ignore


settings = Settings()  # type: ignore
