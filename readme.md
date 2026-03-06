meu-projeto-dagster/
├── dagster_project/          # Seu código Python (Assets, Jobs)
│   ├── __init__.py
│   ├── assets.py             # Onde você criará suas rotinas
│   └── definitions.py        # O "cérebro" que conecta tudo
├── Dockerfile                # Configuração da imagem do seu código
└── docker-compose.yml        # Orquestração do ambiente

docker compose up --build

git config --global user.email "scarlosfreitas@gmail.com"
git config --global user.name "Carlos Freitas"

uv add --dev pandas jupyter ipykernel