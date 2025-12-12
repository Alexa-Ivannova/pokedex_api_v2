import os 

class Config:
    SECRET_KEY = os.environ.get("SECRET_KEY", "secret_key")
    ENV = os.environ.get("FLASK_ENV", "development")
    SQLALCHEMY_DATABASE_URI = os.environ.get("DATABASE_URI", "postgresql://postgres:password@localhost:5432/pokedex2_db")

config= Config()