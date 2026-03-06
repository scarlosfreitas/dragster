FROM python:3.11-slim

WORKDIR /opt/dagster/app

# Instala apenas o necessário para rodar o Dagster core
RUN pip install --upgrade pip && \
    pip install dagster dagster-webserver dagster-graphql

# Copia o restante do código
COPY . .

EXPOSE 3000