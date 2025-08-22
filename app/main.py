from fastapi import FastAPI
from .routes import user, item

# Inicialización de la aplicación FastAPI
app = FastAPI(
    title="API de Items con CRUD y JWT",
    description="Una API para realizar operaciones CRUD en una colección de items, protegida con autenticación JWT.",
    version="1.0.0"
)

# Incluir los routers de los diferentes módulos
# El prefijo ayuda a organizar las rutas, ej: /users/login, /items/
app.include_router(user.router, prefix="/users", tags=["Users"])
app.include_router(item.router, prefix="/items", tags=["Items"])

@app.get("/", tags=["Root"])
def read_root():
    """
    Endpoint raíz para verificar que la API está funcionando.
    """
    return {"message": "¡Bienvenido a la API de Items!"}