# Quitanda.com - Backend API

[![Python](https://img.shields.io/badge/Python-3.14-3776AB?style=for-the-badge&logo=python&logoColor=white)]()
[![FastAPI](https://img.shields.io/badge/FastAPI-0.128-009688?style=for-the-badge&logo=fastapi&logoColor=white)]()
[![Docker](https://img.shields.io/badge/Docker-Ready-2496ED?style=for-the-badge&logo=docker&logoColor=white)]()
[![PostgreSQL](https://img.shields.io/badge/PostgreSQL-16-4169E1?style=for-the-badge&logo=postgresql&logoColor=white)]()

A API backend do **Quitanda.com** atua como o "cérebro" do sistema. Ela centraliza as regras de negócio, persistência de dados e segurança, fornecendo serviços essenciais para as aplicações Frontend Web e App Mobile.

---

## 📖 Índice
- [Ecossistema do Projeto](#ecossistema-do-projeto)
- [Tecnologias Utilizadas](#tecnologias-utilizadas)
- [Configuração Inicial](#configuração-inicial)
- [Executando o Projeto (Docker)](#executando-o-projeto-docker)
- [Trabalhando com o Banco e Alembic](#trabalhando-com-o-banco-e-alembic)
- [Estrutura do Projeto](#estrutura-do-projeto)
- [Documentação da API](#documentação-da-api)

---

## 🌍 Ecossistema do Projeto

Este backend não trabalha de forma isolada. Ele faz parte de um ecossistema completo que compõe a plataforma Quitanda.com:

- **Backend API (Este repositório)**: O núcleo de regras de negócios, validações, integrações e banco de dados.
- **Frontend Web**: Plataforma web voltada para o cliente final, onde é possível visualizar produtos, realizar o checkout dinâmico e acompanhar pedidos.
- **App Quitanda (Mobile)**: Aplicativo voltado para os **vendedores** gerenciarem seus pedidos, receberem notificações Push em tempo real (Alertas de novas compras) e administrarem os produtos e configurações das suas respectivas lojas.

---

## 🚀 Tecnologias Utilizadas

- **Python**: Linguagem base.
- **FastAPI**: Framework web de altíssima performance para a criação da API REST.
- **PostgreSQL**: Banco de dados relacional robusto (comunicação assíncrona via syncpg).
- **SQLAlchemy 2.0 & Alembic**: ORM e ferramenta de migrations para gerenciar as versões e a estrutura do banco de dados de forma previsível.
- **Docker & Docker Compose**: Para containerização, orquestração e padronização absoluta do ambiente de desenvolvimento.
- **PyJWT & Bcrypt**: Responsáveis pela autenticação segura e criptografia (hashing) de senhas.
- **Expo Push API**: Integração para o disparo rápido de notificações Push diretamente para o App dos vendedores.

---

## ⚙️ Configuração Inicial

Antes de rodar o projeto, é necessário configurar as variáveis de ambiente baseadas no template disponível.

1. Faça uma cópia do arquivo de exemplo:
   `ash
   cp .env.example .env
   `
2. Abra o .env e configure as chaves que estiverem vazias ou necessitarem ajuste. Em ambiente de desenvolvimento local, as credenciais pré-configuradas no arquivo geralmente já são o suficiente para conectar com o banco de dados do Docker.

---

## 🐳 Executando o Projeto (Docker)

> **⚠️ Atenção:** Para **garantir a padronização e evitar inconsistências** de configuração entre ambientes e entre desenvolvedores da equipe, o **uso do Docker é o método oficial e obrigatório** para o desenvolvimento e testes deste projeto.

Certifique-se de ter o [Docker](https://www.docker.com/) e o [Docker Compose](https://docs.docker.com/compose/) instalados no seu computador.

1. Para inicializar todo o ecossistema local (API FastAPI, Banco PostgreSQL e Interface PgAdmin), execute na raiz da pasta:
   `ash
   docker compose up -d --build
   `

2. Após os containers subirem, os serviços estarão disponíveis nestes endereços locais:
   - ⚡ **API (FastAPI)**: [http://localhost:8000](http://localhost:8000)
   - 🐘 **PgAdmin (Interface para gerenciar o DB)**: [http://localhost:5050](http://localhost:5050)
   - 🗄️ **PostgreSQL**: (Porta 5432)

3. Para visualizar os logs da API em tempo real (útil para ver print/logs de requisições):
   `ash
   docker compose logs -f api
   `

4. Para desligar a aplicação:
   `ash
   docker compose down
   `

---

## 🗄️ Trabalhando com o Banco e Alembic

Todas as operações de criação de tabelas e atualizações de colunas do banco de dados devem ser feitas usando o Alembic. Para mantermos a consistência do ambiente, execute os comandos do Alembic **por dentro do container** da API.

**1. Sincronizar (aplicar) todas as migrations (Atualizar o banco para a última versão):**
`ash
docker compose exec api alembic upgrade head
`

**2. Criar uma nova migration (Execute isso após criar ou alterar algum Model no código):**
`ash
docker compose exec api alembic revision --autogenerate -m "sua_mensagem_descritiva"
`

**3. Desfazer a última migration aplicada (Rollback em caso de erro):**
`ash
docker compose exec api alembic downgrade -1
`

---

## 📁 Estrutura do Projeto

O código-fonte está estruturado de maneira isolada (Clean Architecture) focado em domínios de negócio. Para se aprofundar, veja nossas documentações dedicadas:

- 📐 **[Arquitetura e Camadas](./docs/ARQUITETURA.md)**: Explicação teórica sobre o fluxo de requisições, dependências e patterns do código.
- 📦 **[Domínios de Negócio](./docs/DOMINIOS.md)**: O que faz cada contexto da aplicação (Pedidos, Produtos, Vendedores, Comunidades).

Visão geral dos principais diretórios:
`	ext
.
├── alembic/         # Scripts de versões e histórico do banco de dados
├── app/             # Código-fonte da aplicação
│   ├── database/    # Configuração de conexão e session do SQLAlchemy
│   ├── domain/      # Regras de negócios isoladas (Service, Repositories, Interfaces)
│   ├── http/        # Contratos HTTP (Schemas Pydantic, Mappers)
│   ├── routers/     # Controladores REST (Endpoints do FastAPI)
│   └── utils/       # Ferramentas auxiliares e de infraestrutura
├── docs/            # Documentação rica e fluxogramas
├── storage/         # Persistência de uploads locais no desenvolvimento
├── docker-compose.yml
└── Dockerfile
`

---

## 📚 Documentação da API

Graças ao FastAPI, a documentação de todos os endpoints está disponível de forma automática, pronta para ser testada pelo navegador. Com o Docker rodando, visite:

- **Swagger UI**: [http://localhost:8000/docs](http://localhost:8000/docs) *(Recomendado para testar endpoints visualmente e entender schemas)*.
- **ReDoc**: [http://localhost:8000/redoc](http://localhost:8000/redoc) *(Ótimo para uma leitura linear e organizada da documentação)*.

