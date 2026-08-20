# Arquitetura do Backend (Quitanda.com)

O backend do projeto **Quitanda.com** foi desenhado seguindo princípios de **Arquitetura Limpa (Clean Architecture)** e **Domain-Driven Design (DDD)**. O objetivo é manter o código altamente testável, manutenível e desacoplado, permitindo que a lógica de negócios seja independente de frameworks e bancos de dados.

## 🏢 Visão Geral das Camadas

A aplicação está dividida em 4 camadas principais dentro da pasta `app/`:

### 1. `domain/` (Camada de Domínio / Regras de Negócio)
Esta é a camada central da aplicação. Ela **não depende** de nenhuma outra camada do sistema (nem do banco de dados, nem das rotas HTTP).
- **Entidades (`.py`)**: Modelos puros que representam o negócio (ex: `Usuario`, `Pedido`, `Vendedor`).
- **Serviços (`*_service.py`)**: Contêm as regras de negócio puras. É aqui que o estoque é validado, os pedidos são processados e as permissões de transição de estado acontecem.
- **Interfaces / Repositórios (`interfaces/`)**: Classes abstratas (contratos) que definem como os dados devem ser salvos e buscados, mas sem implementá-los (Inversão de Dependência).
- **DTOs (`dto/`)**: *Data Transfer Objects*. Estruturas que definem o formato dos dados que entram para as operações do domínio.
- **Errors (`*_errors.py`)**: Exceções customizadas do domínio (ex: `UsuarioSemPermissaoError`).

### 2. `database/` (Camada de Infraestrutura / Persistência)
Responsável por interagir com o banco de dados (PostgreSQL/SQLite). Ela **implementa** as interfaces definidas na camada de Domínio.
- **Models (`models/`)**: Mapeamentos do SQLAlchemy que representam as tabelas reais do banco de dados.
- **Repositories (`repositories/`)**: Classes que herdam das interfaces do Domínio e usam o SQLAlchemy para executar `SELECT`, `INSERT`, `UPDATE` no banco. 

### 3. `http/` e `routers/` (Camada de Apresentação / Delivery)
Esta é a "porta de entrada" da aplicação para o mundo externo.
- **Routers (`routers/`)**: Os controladores do FastAPI. Eles recebem as requisições, chamam os `Services` do Domínio e retornam as respostas.
- **Schemas (`http/schemas/`)**: Modelos Pydantic usados para validação de payload (entrada) e serialização de respostas (saída) na API.
- **Mappers (`http/mappers/`)**: Funções auxiliares para transformar entidades de domínio puras em Schemas de resposta (DTOs de saída).

### 4. `core/` e Dependências (`dependencies.py`)
- **`dependencies.py`**: Arquivo responsável pela **Injeção de Dependência** (DI). Ele ensina o FastAPI como instanciar repositórios e serviços, "costurando" a camada de `database/` na camada de `domain/` para os `routers/` consumirem.
- **`core/`**: Funcionalidades transversais do sistema (ex: Tratamento global de exceções, disparos de Push Notifications para o Expo).

## 🔀 Fluxo de uma Requisição

Quando um usuário faz uma requisição (ex: Fazer um Pedido):
1. **Router (`routers/pedidos.py`)**: O FastAPI recebe a rota `/pedidos/publico`. Ele valida o payload usando Pydantic.
2. **Dependency Injection**: O FastAPI injeta o `PedidoService` na função do router.
3. **Service (`domain/pedidos/pedido_service.py`)**: O serviço aplica as regras de negócio (ex: verifica se o produto está ativo, abate estoque).
4. **Repository (`database/repositories/pedido.py`)**: O serviço manda salvar a entidade `Pedido`. O repositório converte a entidade no `PedidoModel` do SQLAlchemy e salva no banco.
5. **Retorno**: O serviço devolve a entidade `Pedido`, que o router passa por um **Mapper** para virar JSON, e devolve para o cliente.

## 📦 Banco de Dados e Migrations
O banco de dados é gerido de forma declarativa.
- Qualquer mudança estrutural no banco (ex: adicionar uma coluna) deve ser feita nos arquivos em `app/database/models/`.
- Após alterar o modelo, o **Alembic** é utilizado para gerar um script de migração.
- Comando para gerar migração: `alembic revision --autogenerate -m "sua mensagem"`.
- Comando para aplicar: `alembic upgrade head`.
