import os
from sqlalchemy.orm import Session
from app.core.database import SessionLocal, engine, Base
from app.models.user import User
from passlib.context import CryptContext
from dotenv import load_dotenv

# Carrega o .env da raiz
load_dotenv(dotenv_path="../.env")

# Configuração para criptografia de senha
pwd_context = CryptContext(schemes=["bcrypt_sha256"], deprecated="auto")

def init_db():
    # Cria as tabelas no banco de dados se não existirem
    print("Iniciando criação das tabelas...")
    Base.metadata.create_all(bind=engine)
    
    db = SessionLocal()
    try:
        # Verifica se já existe o usuário supervisao para não duplicar
        user_sup = db.query(User).filter(User.username == os.getenv("USER_SUPERVISAO")).first()
        
        if not user_sup:
            print("Criando usuário de supervisão...")
            new_sup = User(
                username=os.getenv("USER_SUPERVISAO"),
                hashed_password=pwd_context.hash(os.getenv("PASS_SUPERVISAO")),
                role="supervisao"
            )
            db.add(new_sup)
            
            print("Criando usuário de operador...")
            new_op = User(
                username=os.getenv("USER_OPERADOR"),
                hashed_password=pwd_context.hash(os.getenv("PASS_OPERADOR")),
                role="operador"
            )
            db.add(new_op)
            
            db.commit()
            print("✅ Banco de dados inicializado com sucesso!")
        else:
            print("⚠️ Usuários já existem no banco. Pulando inicialização.")
            
    except Exception as e:
        print(f"❌ Erro ao inicializar o banco: {e}")
    finally:
        db.close()

if __name__ == "__main__":
    init_db()