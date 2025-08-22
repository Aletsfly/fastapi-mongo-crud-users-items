from pydantic import BaseModel, Field, EmailStr
from typing import Optional

# Modelo para un Item en la base de datos
class ItemSchema(BaseModel):
    name: str = Field(..., min_length=1, max_length=50)
    description: str = Field(..., min_length=1, max_length=300)
    price: float = Field(..., gt=0)

    class Config:
        # CORRECCIÓN: 'schema_extra' se renombró a 'json_schema_extra'
        json_schema_extra = {
            "example": {
                "name": "Laptop XYZ",
                "description": "Una laptop potente para desarrollo.",
                "price": 1250.50
            }
        }

# Modelo para actualizar un Item
class UpdateItemSchema(BaseModel):
    name: Optional[str] = Field(None, min_length=1, max_length=50)
    description: Optional[str] = Field(None, min_length=1, max_length=300)
    price: Optional[float] = Field(None, gt=0)

    class Config:
        # CORRECCIÓN: 'schema_extra' se renombró a 'json_schema_extra'
        json_schema_extra = {
            "example": {
                "name": "Laptop XYZ Pro",
                "description": "Una versión mejorada de la laptop.",
                "price": 1500.00
            }
        }

# Modelo para registrar un nuevo usuario
class UserSchema(BaseModel):
    fullname: str = Field(...)
    email: EmailStr = Field(...)
    password: str = Field(...)

    class Config:
        # CORRECCIÓN: 'schema_extra' se renombró a 'json_schema_extra'
        json_schema_extra = {
            "example": {
                "fullname": "Alexandro Lopez",
                "email": "alex.lopez@example.com",
                "password": "una_contraseña_segura"
            }
        }

# Modelo para el login de un usuario
class UserLoginSchema(BaseModel):
    email: EmailStr = Field(...)
    password: str = Field(...)

    class Config:
        # CORRECCIÓN: 'schema_extra' se renombró a 'json_schema_extra'
        json_schema_extra = {
            "example": {
                "email": "alex.lopez@example.com",
                "password": "una_contraseña_segura"
            }
        }
