from sqlalchemy.orm import Session
from . import models, schemas
from passlib.context import CryptContext

# Configuración para encriptar contraseñas
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# --- LÓGICA DE USUARIOS ---

def get_user_by_email(db: Session, email: str):
    """Busca un usuario por su correo electrónico."""
    return db.query(models.User).filter(models.User.email == email).first()

def create_user(db: Session, user: schemas.UserCreate):
    """Registra un nuevo usuario con la contraseña encriptada."""
    hashed_password = pwd_context.hash(user.password)
    db_user = models.User(
        email=user.email,
        full_name=user.full_name,
        hashed_password=hashed_password
    )
    db.add(db_user)
    db.commit()
    db.refresh(db_user)
    return db_user

# --- LÓGICA DEL INTERRUPTOR (CHECK-IN) ---

def update_user_check_in(db: Session, user_id: int):
    """Actualiza la fecha de 'última señal de vida'."""
    db_user = db.query(models.User).filter(models.User.id == user_id).first()
    if db_user:
        db_user.last_check_in = models.datetime.utcnow()
        db_user.is_alive = True # Por si se había marcado como fallecido por error
        db.commit()
        db.refresh(db_user)
    return db_user

# --- LÓGICA DE SECRETOS ---

def create_user_secret(db: Session, secret: schemas.SecretCreate, user_id: int):
    """Guarda un nuevo secreto (contraseña, suscripción, etc.) para un usuario."""
    db_secret = models.Secret(**secret.dict(), owner_id=user_id)
    db.add(db_secret)
    db.commit()
    db.refresh(db_secret)
    return db_secret

def get_user_secrets(db: Session, user_id: int):
    """Lista todos los secretos de un usuario específico."""
    return db.query(models.Secret).filter(models.Secret.owner_id == user_id).all()