import os
from dotenv import load_dotenv

# Carrega o .env da raiz do projeto
load_dotenv(dotenv_path="../.env")

class Settings:
    PROJECT_NAME: str = "Wechsel Relatórios"
    
    # Banco de Dados
    DB_USER = os.getenv("DB_USER")
    DB_PASSWORD = os.getenv("DB_PASSWORD")
    DB_NAME = os.getenv("DB_NAME")
    DB_HOST = os.getenv("DB_HOST", "localhost")
    DB_PORT = os.getenv("DB_PORT", "5432")
    
    DATABASE_URL = f"postgresql://{DB_USER}:{DB_PASSWORD}@{DB_HOST}:{DB_PORT}/{DB_NAME}"

    # Segurança
    JWT_SECRET = os.getenv("JWT_SECRET", "super-secret-key")
    ALGORITHM = "HS256"
    ACCESS_TOKEN_EXPIRE_MINUTES = 60 * 24  # 1 dia

settings = Settings()