from pydantic import BaseModel, EmailStr
from typing import List, Optional
from datetime import datetime

# --- SCHEMAS DE CONTACTOS ---
class TrustedContactBase(BaseModel):
    name: str
    email: EmailStr

class TrustedContactCreate(TrustedContactBase):
    pass # Se usa cuando creamos un contacto (Vercel -> Backend)

class TrustedContact(TrustedContactBase):
    id: int
    owner_id: int

    class Config:
        from_attributes = True # Permite a Pydantic leer modelos de SQLAlchemy

# --- SCHEMAS DE SECRETOS ---
class SecretBase(BaseModel):
    title: str
    encrypted_content: str
    category: Optional[str] = "General"

class SecretCreate(SecretBase):
    pass

class Secret(BaseModel):
    id: int
    owner_id: int

    class Config:
        from_attributes = True

# --- SCHEMAS DE USUARIO ---
class UserBase(BaseModel):
    email: EmailStr
    full_name: Optional[str] = None

class UserCreate(UserBase):
    password: str # Solo se pide al registrarse

class User(UserBase):
    id: int
    last_check_in: datetime
    is_alive: bool
    grace_period_days: int
    
    # Esto permite que cuando pidas un usuario, el JSON traiga sus secretos y contactos
    secrets: List[Secret] = []
    contacts: List[TrustedContact] = []

    class Config:
        from_attributes = True