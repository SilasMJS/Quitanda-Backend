# API Quitanda.com 🍓

API para a plataforma Quitanda.com, um e-commerce focado em conectar vendedores locais de bairros com consumidores da região de Teresina. O objetivo é fortalecer o comércio local e facilitar o acesso a produtos frescos e artesanais.

## 📋 Índice

- [Sobre o Projeto](#-sobre-o-projeto)
- [Principais Funcionalidades](#-principais-funcionalidades)
- [Tecnologias Utilizadas](#-tecnologias-utilizadas)
- [Como Começar](#-como-começar)
  - [Pré-requisitos](#pré-requisitos)
  - [Instalação](#instalação)
- [Como Usar a API](#-como-usar-a-api)
- [Rodando os Testes](#-rodando-os-testes)
- [Estrutura do Projeto](#-estrutura-do-projeto)
- [Contribuição](#-contribuição)
- [Licença](#-licença)

## 📖 Sobre o Projeto

Este repositório contém o código-fonte do backend da plataforma Quitanda.com. A API é responsável por toda a lógica de negócio, incluindo o cadastro de vendedores, a organização por bairros, a busca de produtos e a gestão de dados geográficos para integração com mapas.

## ✨ Principais Funcionalidades

- [x] Cadastro de Vendedores com informações de contato e localização.
- [x] Cadastro dinâmico de Bairros (um bairro é criado automaticamente se for o primeiro vendedor daquela localidade).
- [x] Listagem de todos os Bairros com vendedores ativos.
- [x] Busca de todos os Vendedores de um Bairro específico.
- [x] API documentada automaticamente com Swagger UI e ReDoc.

## 🚀 Tecnologias Utilizadas

A stack principal utilizada neste projeto é:

- **Framework:** [FastAPI](https://fastapi.tiangolo.com/)
- **Banco de Dados:** [PostgreSQL](https://www.postgresql.org/)
- **ORM:** [SQLAlchemy](https://www.sqlalchemy.org/)
- **Migrações de DB:** [Alembic](https://alembic.sqlalchemy.org/)
- **Validação de Dados:** [Pydantic](https://pydantic-docs.helpmanual.io/)
- **Servidor ASGI:** [Uvicorn](https://www.uvicorn.org/)
- **Testes:** [Pytest](https://docs.pytest.org/) e [HTTPX](https://www.python-httpx.org/)
- **Gerenciamento de Ambiente:** [Poetry](https://python-poetry.org/docs/)

## 🏁 Como Começar

Siga os passos abaixo para ter uma cópia do projeto rodando na sua máquina local.

### Pré-requisitos

- [Python 3.12+](https://www.python.org/downloads/)
- [PostgreSQL](https://www.postgresql.org/download/) (ou Docker para rodar uma instância)
- [Git](https://git-scm.com/downloads/)

### Instalação

1. **Clone o repositório:**

    ```bash
    git clone [https://github.com/SEU_USUARIO/quitanda.com.git](https://github.com/SEU_USUARIO/quitanda.com.git)
    cd quitanda.com
    ```

2. **Crie e ative o ambiente virtual:**

    > Importante: Configurar o poetry para criar o `.venv` na pasta do projeto
    > `poetry config virtualenvs.in-project true`

    ```bash
    # Para Linux/macOS
    poetry install # ou poetry install --no-root
    source .venv/bin/activate

    # Para Windows
    poetry install # ou poetry install --no-root
    .\.venv\Scripts\activate
    ```

3. **Configure as variáveis de ambiente:**
    - Crie uma cópia do arquivo de exemplo `.env.example` e renomeie para `.env`.

      ```bash
      cp .env.example .env
      ```

    - Abra o arquivo `.env` e preencha com as suas credenciais do banco de dados PostgreSQL.

      ```dotenv
      DATABASE_URL="postgresql://USUARIO:SENHA@HOST:PORTA/NOME_DO_DB"
      ```

4. **Aplique as migrações no banco de dados:**
    - Este comando criará todas as tabelas (`bairros`, `vendedores`) no seu banco de dados.

    ```bash
    alembic upgrade head
    ```

## ▶️ Rodando a Aplicação

Com tudo instalado, inicie o servidor de desenvolvimento com Uvicorn:

```bash
uvicorn app.main:app --reload
