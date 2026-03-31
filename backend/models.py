from sqlalchemy import Column, Integer, String, DateTime, ForeignKey, Boolean, Text # Tipos de datos de la DB.
from sqlalchemy.orm import relationship # función de SQLAlchemy.
from datetime import datetime, timedelta # Importacion librerias de Tiempo.
from .database import Base # Archivo de conexion para los otros modelos.

class User(Base):
    __tablename__ = "users" # Nombre físico de la tabla en Postgres

    id = Column(Integer, primary_key=True, index=True) # Identificador único
    email = Column(String, unique=True, index=True, nullable=False) # El correo no se puede repetir
    hashed_password = Column(String, nullable=False) # La contraseña ya encriptada
    full_name = Column(String) # Nombre del usuario.
    
    # Lógica del Interruptor
    last_check_in = Column(DateTime, default=datetime.utcnow) # Se marca cuando el usuario se registra
    is_alive = Column(Boolean, default=True) # Estado del usuario
    grace_period_days = Column(Integer, default=30) # Tiempo de espera personalizado

    # Relaciones (Atajos de Python)
    secrets = relationship("Secret", back_populates="owner")
    contacts = relationship("TrustedContact", back_populates="owner")

class Secret(Base):
    __tablename__ = "secrets"

    id = Column(Integer, primary_key=True, index=True)
    title = Column(String, index=True) # Ej: "Clave caja fuerte"
    encrypted_content = Column(Text, nullable=False) # Contenido cifrado (muy largo)
    category = Column(String) # Para filtrar en el Frontend (Redes, Bancos, etc.)
    
    # Llave Foránea: Une este secreto con un usuario específico
    owner_id = Column(Integer, ForeignKey("users.id"))

    # Relación inversa
    owner = relationship("User", back_populates="secrets")

class TrustedContact(Base):
    __tablename__ = "trusted_contacts"

    id = Column(Integer, primary_key=True, index=True)
    name = Column(String, nullable=False)
    email = Column(String, nullable=False) # Email del familiar
    owner_id = Column(Integer, ForeignKey("users.id"))

    owner = relationship("User", back_populates="contacts")