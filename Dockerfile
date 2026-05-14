# Immagine base Python
FROM python:3.11-slim

# Working directory
WORKDIR /app

# Copia file progetto
COPY . /app

# Installa dipendenze
RUN pip install --no-cache-dir flask

# Espone la porta Flask
EXPOSE 5000

# Avvia applicazione
CMD ["python", "app.py"]