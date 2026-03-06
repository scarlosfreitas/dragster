FROM python:3.11-slim

# Instala dependências de sistema (incluindo o GIT)
RUN apt-get update && apt-get install -y --no-install-recommends \
    git \
    curl \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 1. Instala apenas o essencial do sistema
RUN apt-get update && apt-get install -y --no-install-recommends \
    curl \
    gnupg2 \
    ca-certificates \
    git \
    build-essential \
    && rm -rf /var/lib/apt/lists/*

# 2. Configura o repositório do Google Chrome sem precisar de software-properties
RUN curl -fSsL https://dl.google.com/linux/linux_signing_key.pub | gpg --dearmor | tee /usr/share/keyrings/google-chrome.gpg > /dev/null \
    && echo "deb [arch=amd64 signed-by=/usr/share/keyrings/google-chrome.gpg] http://dl.google.com/linux/chrome/deb/ stable main" | tee /etc/apt/sources.list.d/google-chrome.list

# 3. Instala o Chrome e as libs de dependência (unificadas para evitar erro 100)
RUN apt-get update && apt-get install -y --no-install-recommends \
    google-chrome-stable \
    libnss3 \
    libgbm1 \
    libasound2 \
    && apt-get clean \
    && rm -rf /var/lib/apt/lists/*

# Instalar o uv
COPY --from=ghcr.io/astral-sh/uv:latest /uv /uv/bin/
ENV PATH="/uv/bin:$PATH"

WORKDIR /opt/dagster/app

# Instala apenas o necessário para rodar o Dagster core
# RUN pip install --no-cache-dir dagster dagster-webserver dagster-graphql
# Instalar dependências usando uv
RUN uv pip install --system \
    dagster \
    dagster-webserver \
    dagster-graphql \
    selenium \
    webdriver-manager \
    requests \
    tenacity \
    undetected-chromedriver

# Copia o restante do código
COPY . .

EXPOSE 3000