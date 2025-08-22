from fastapi import APIRouter, Body, HTTPException, status
from passlib.context import CryptContext
from bson import ObjectId

from database import get_user_collection
from models import UserSchema, UserLoginSchema
from auth.jwt_handler import signJWT

router = APIRouter()
user_collection = get_user_collection()
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

# Helper para verificar contraseñas
def verify_password(plain_password, hashed_password):
    return pwd_context.verify(plain_password, hashed_password)

# Helper para hashear contraseñas
def get_password_hash(password):
    return pwd_context.hash(password)

@router.post("/signup", tags=["Users"], status_code=status.HTTP_201_CREATED)
async def user_signup(user: UserSchema = Body(...)):
    """Endpoint para registrar un nuevo usuario."""
    # Verificar si el email ya existe
    existing_user = await user_collection.find_one({"email": user.email})
    if existing_user:
        raise HTTPException(status_code=400, detail="Email already registered")

    # Hashear la contraseña antes de guardarla
    user.password = get_password_hash(user.password)
    
    # Insertar el nuevo usuario en la base de datos
    new_user = await user_collection.insert_one(user.dict())
    
    # Devolver un mensaje de éxito
    return {"message": "User created successfully", "user_id": str(new_user.inserted_id)}


@router.post("/login", tags=["Users"])
async def user_login(user: UserLoginSchema = Body(...)):
    """Endpoint para el login de usuarios y generación de token."""
    # Buscar al usuario por su email
    db_user = await user_collection.find_one({"email": user.email})
    
    # Si el usuario no existe o la contraseña es incorrecta, lanzar error
    if db_user is None or not verify_password(user.password, db_user["password"]):
        raise HTTPException(status_code=401, detail="Invalid email or password")
    
    # Si las credenciales son correctas, generar y devolver el token JWT
    return signJWT(str(db_user["_id"]))