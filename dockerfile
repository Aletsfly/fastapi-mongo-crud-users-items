# Usa una imagen base oficial de Python
FROM python:3.9-slim

# Establece el directorio de trabajo dentro del contenedor
WORKDIR /app

# Copia el archivo de requerimientos al contenedor
COPY requirements.txt .

# Actualiza pip e instala las dependencias de Python
RUN python -m pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# Copia el código de la aplicación al directorio de trabajo
COPY ./app /app

# Expone el puerto que la aplicación usará
EXPOSE 8000

# Comando para correr la aplicación usando Uvicorn como un módulo de Python
# Esto evita problemas con el PATH del sistema dentro del contenedor.
CMD ["python", "-m", "uvicorn", "main:app", "--host", "0.0.0.0", "--port", "8000", "--reload"]
