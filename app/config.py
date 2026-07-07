import os

from dotenv import load_dotenv

load_dotenv()


class Config:
    SECRET_KEY = os.getenv("SECRET_KEY", "dev-secret-key")

    SQLALCHEMY_DATABASE_URI = (
        f"mysql+pymysql://"
        f"{os.getenv('DB_USER')}:{os.getenv('DB_PASSWORD')}"
        f"@{os.getenv('DB_HOST')}:{os.getenv('DB_PORT')}"
        f"/{os.getenv('DB_NAME')}?charset=utf8mb4"
    )

    SQLALCHEMY_TRACK_MODIFICATIONS = False

    # mail config
    MAIL_SERVER = f"{os.getenv('MAIL_SERVER')}"
    MAIL_PORT = 587
    MAIL_USE_TLS = True
    MAIL_USE_SSL = False
    MAIL_USERNAME = f"{os.getenv('MAIL_USERNAME')}"
    MAIL_PASSWORD = f"{os.getenv('MAIL_PASSWORD')}"
    MAIL_DEFAULT_SENDER = f"{os.getenv('MAIL_USERNAME')}"
