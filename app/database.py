import os
import motor.motor_asyncio
from dotenv import load_dotenv

# Cargar variables de entorno desde el archivo .env
load_dotenv()

MONGO_URL = os.getenv("MONGO_URL")
DATABASE_NAME = os.getenv("DATABASE_NAME")

# Crear una instancia del cliente de MongoDB
client = motor.motor_asyncio.AsyncIOMotorClient(MONGO_URL)

# Obtener la base de datos
database = client[DATABASE_NAME]

# Función para obtener la colección de items
def get_item_collection():
    return database.get_collection("items")

# Función para obtener la colección de usuarios
def get_user_collection():
    return database.get_collection("users")

# Helper para convertir un documento de MongoDB (con ObjectId) a un diccionario Python
def item_helper(item) -> dict:
    return {
        "id": str(item["_id"]),
        "name": item["name"],
        "description": item["description"],
        "price": item["price"],
    }

def user_helper(user) -> dict:
    return {
        "id": str(user["_id"]),
        "fullname": user["fullname"],
        "email": user["email"],
    }
