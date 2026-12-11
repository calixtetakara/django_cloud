FROM python:3.12-slim

ENV PYTHONDONTWRITEBYTECODE=1
ENV PYTHONUNBUFFERED=1

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY . .

# Crée le dossier staticfiles et collecte les fichiers statiques
RUN mkdir -p staticfiles && python manage.py collectstatic --noinput

EXPOSE 8000

# Applique les migrations et démarre Gunicorn sur 0.0.0.0:8000
CMD ["sh", "-c", "python manage.py migrate --noinput && gunicorn config.wsgi:application --bind 0.0.0.0:8000"]
