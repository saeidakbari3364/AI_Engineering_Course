import os
from pydantic import Field
from pydantic_settings import BaseSettings
from pydantic_settings import SettingsConfigDict
from functools import lru_cache


class Settings(BaseSettings):
    model_config = SettingsConfigDict(
        env_file='.env',
        extra='ignore',
        env_prefix='APP_'
    )
    mode: str = 'development'
    token_minutes: int = Field(default=30, ge=1, le=60)
    # db_url: str = Field(default='postgresql+psycopy://user:password@db_address:5432/coursedb')
    db_url: str = Field(default='sqlite:///./course.db')
    secret_key: str = Field(min_length=32)


@lru_cache
def get_settings():
    return Settings()


def get_app_mode():
    return os.getenv("APP_MODE", "development")


# if __name__=="__main__":
#     print(get_app_mode())
