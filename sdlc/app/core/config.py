import os

def get_app_mode():
    return os.getenv("APP_MODE", "development")