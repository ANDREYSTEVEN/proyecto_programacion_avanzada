from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
import os

# Railway inyecta DATABASE_URL automáticamente al enlazar el servicio de Postgres
SQLALCHEMY_DATABASE_URL = os.getenv("DATABASE_URL")

# Para que funcione con SQLAlchemy y PostgreSQL moderno, a veces hay que ajustar el prefijo
if SQLALCHEMY_DATABASE_URL and SQLALCHEMY_DATABASE_URL.startswith("postgres://"):
    SQLALCHEMY_DATABASE_URL = SQLALCHEMY_DATABASE_URL.replace("postgres://", "postgresql://", 1)

engine = create_engine(SQLALCHEMY_DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

# Dependencia para obtener la sesión de DB en las rutas
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()