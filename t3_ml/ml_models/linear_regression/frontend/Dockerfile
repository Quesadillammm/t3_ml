FROM python:3.10-slim

WORKDIR /frontend

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY ..

# COMANDO PARA CORRER DJANGO EN PRODUCCIÓN USANDO GUNICORN
CMD  gunicorn config.wsgi:application --blind 0.0.0.0$ {PORT:-8001}