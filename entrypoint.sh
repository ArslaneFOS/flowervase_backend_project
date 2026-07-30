#!/bin/sh
set -e

# Ensure env defaults
: "${PORT:=8000}"
: "${SQLITE_PATH:=/var/lib/db/db.sqlite3}"
: "${MEDIA_ROOT:=/var/lib/media}"
: "${STATIC_ROOT:=/var/lib/static}"

# Create directories
mkdir -p "$(dirname "$SQLITE_PATH")"
mkdir -p "$MEDIA_ROOT"
mkdir -p "$STATIC_ROOT"

# Run migrations and collectstatic
python manage.py migrate --noinput
python manage.py collectstatic --noinput

exec gunicorn flowervase_backend_project.wsgi:application --bind 0.0.0.0:${PORT} --workers 3
