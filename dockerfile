FROM python:3.11-slim

# Instala dependências de sistema (incluindo o GIT)
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

WORKDIR /opt/dagster/app

# Instala apenas o necessário para rodar o Dagster core
RUN pip install --no-cache-dir dagster dagster-webserver dagster-graphql

# Copia o restante do código
COPY . .

EXPOSE 3000