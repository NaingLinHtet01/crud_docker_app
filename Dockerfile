# Use official python slim image
FROM python:3.11-slim

# set workdir
WORKDIR /usr/src/app

# avoid interactive prompts
ENV DEBIAN_FRONTEND=noninteractive

# Install system deps (for psycopg2 and netcat)
RUN apt-get update && apt-get install -y --no-install-recommends \
    gcc \
    libpq-dev \
    netcat \
  && rm -rf /var/lib/apt/lists/*

# Copy only requirements first (cache)
COPY app/requirements.txt ./requirements.txt
RUN pip install --no-cache-dir -r requirements.txt

# Copy app code
COPY app ./app
COPY entrypoint.sh /entrypoint.sh
RUN chmod +x /entrypoint.sh

# Expose port
EXPOSE 5000

# Environment defaults (overridable by docker-compose)
ENV POSTGRES_HOST=db
ENV POSTGRES_PORT=5432
ENV PORT=5000

CMD ["/entrypoint.sh"]
