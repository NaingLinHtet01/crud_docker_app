#!/usr/bin/env bash
set -e

# Wait for Postgres to be ready
host="${POSTGRES_HOST:-db}"
port="${POSTGRES_PORT:-5432}"

echo "Waiting for postgres at $host:$port..."

# simple loop waiting for connection
while ! nc -z "$host" "$port"; do
  echo "Postgres not available yet - sleeping 1s"
  sleep 1
done

echo "Postgres available - starting app"

# run gunicorn (production-like server)
exec gunicorn "app.app:create_app()" -b 0.0.0.0:5000 --workers=2 --threads=4
