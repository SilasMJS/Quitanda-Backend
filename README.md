# Quitanda.com - Backend API

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-0.128-009688?style=for-the-badge&logo=fastapi&logoColor=white)]()
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)]()

A API backend do Quitanda.com atua como o "cérebro" do sistema. Ela fornece os serviços para as aplicações Frontend Web e App Mobile, lidando com regras de negócio, persistência de dados e segurança (autenticação de usuários, gerenciamento de produtos, etc).

## 🚀 Tecnologias Utilizadas

- **Python**: Linguagem base (requer versão 3.10+, idealmente a descrita no `pyproject.toml`).
- **FastAPI**: Framework web moderno e rápido para a criação da API REST.
- **SQLAlchemy 2.0**: ORM (Object Relational Mapper) para interagir com o banco de dados.
- **Alembic**: Ferramenta de migrações para gerenciar o esquema do banco de dados ao longo do tempo.
- **PostgreSQL / SQLite**: Bancos de dados suportados para persistência (`asyncpg` / `aiosqlite`).
- **UV / Poetry**: Para gerenciamento super-rápido de dependências.
- **PyJWT & Bcrypt**: Para autenticação e hashing de senhas.
- **Expo Push API**: Integração nativa para disparo de **notificações Push em tempo real** para o aplicativo mobile dos vendedores quando novos pedidos são feitos.
- **Docker & Docker Compose**: Para containerização e padronização do ambiente local e de produção.

## 🚀 Funcionalidades Chave
- **Checkout Dinâmico Sem Login**: API estruturada para aceitar pedidos com dados parciais (gerando pré-cadastros de clientes), validando estoque, agrupando por vendedor e disparando alertas Push para os parceiros instantaneamente.

## 🏃 Como Inicializar o Projeto

Você pode rodar o projeto de duas formas principais: via Docker (recomendado) ou localmente com Python.

### Opção 1: Usando Docker (Recomendado)

O projeto já contém os arquivos para rodar via Docker e `docker-compose`.

1. Acesse o diretório:
   ```bash
   cd quitanda-backend-main
   ```
2. Suba o ambiente com o Docker Compose:
   ```bash
   docker compose up --build
   ```
   Isso irá iniciar o banco de dados e a API FastAPI.

### Opção 2: Localmente via UV (ou pip)

1. Tenha o [Python](https://www.python.org/) instalado.
2. Navegue até a pasta:
   ```bash
   cd quitanda-backend-main
   ```
3. Crie o ambiente virtual e instale as dependências usando `uv` (ou o gerenciador padrão configurado no seu sistema):
   ```bash
   uv sync
   # ou `pip install -r requirements.txt` / `poetry install` dependendo do seu fluxo exato
   ```
4. Aplique as migrações do banco de dados:
   ```bash
   alembic upgrade head
   ```
5. Inicie o servidor FastAPI localmente:
   ```bash
   fastapi dev app/main.py
   # ou `uvicorn app.main:app --reload`
   ```

A API estará acessível em `http://localhost:8000`. A documentação interativa (Swagger) estará em `http://localhost:8000/docs`.

## 📖 Documentação

Este projeto possui uma documentação técnica estruturada para facilitar o entendimento do código. Consulte os links abaixo:

- 🏗️ **[Arquitetura e Camadas](./docs/ARQUITETURA.md)**: Explicação sobre Clean Architecture e ciclo de requisições.
- 📦 **[Domínios de Negócio](./docs/DOMINIOS.md)**: Detalhamento dos contextos (Pedidos, Usuários, Produtos, etc).

Além disso, o projeto possui fluxos configurados de **CI/CD** usando GitHub Actions (em `.github/workflows/ci-cd.yml`). Para entender o deploy em produção, consulte os detalhes anteriores deste arquivo ou a pasta raiz do backend.
