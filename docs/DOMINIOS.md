# Domínios de Negócio (Quitanda.com)

A aplicação está dividida em contextos ou "domínios" de negócio (seguindo a ideia de Bounded Contexts). Cada domínio reside dentro da pasta `app/domain/`. Abaixo estão as descrições dos principais domínios do sistema:

## 👤 Auth & Usuários (`auth/` e `usuarios/`)
Gerencia a identidade de quem acessa o sistema.
- **Auth**: Lida com a geração e validação de tokens JWT (Access Token e Refresh Token), autenticação de senhas, além de Decorators (`@require_roles`) para proibir acessos indevidos em rotas fechadas.
- **Usuários**: Entidade base (`Usuario`). Todos no sistema são usuários. A diferenciação entre Cliente, Vendedor e Admin se dá através da coluna `tipo`. 
- **Cadastro Simplificado**: Uma funcionalidade crucial que permite a geração de "pré-cadastros" quando clientes sem conta realizam pedidos públicos, registrando-os através de um telefone para futuro login ou contato.

## 🧑‍🌾 Vendedores (`vendedores/`)
Domínio central para a operação do aplicativo móvel.
- Gerencia o "Perfil de Vendedor" (nome fantasia, imagem).
- **Produtos do Vendedor (Estoque)**: Um vendedor "pega" um produto base (catálogo global) e adiciona ao seu próprio estoque, estipulando seu **Preço**, **Quantidade em Estoque** e informando se está disponível.
- **Horário de Funcionamento**: Controle de horários e dias da semana em que o vendedor atende/entrega.

## 🍎 Produtos (`produtos/`)
Catálogo global (Master Data) de produtos.
- Mantido por Administradores.
- Garante que a plataforma tenha padronização (Ex: todos usam a mesma foto e nome base para "Laranja Pera"). O vendedor apenas se associa a este catálogo base e define seu próprio preço e estoque (no domínio de vendedores).

## 🏘 Comunidades (`comunidades/`)
Agrupamentos regionais ou associativos de vendedores.
- Clientes podem buscar vendedores filtrando pela comunidade a que pertencem.
- O sistema permite carregar um catálogo agrupado de todos os produtos vendidos por todos os vendedores de uma mesma comunidade.

## 🛒 Pedidos (`pedidos/`)
O domínio responsável por transações (Vendas e Reservas).
- Lida com a criação de pedidos (tanto logados quanto em modo "Público").
- Possui regras complexas para garantir que pedidos só sejam feitos se houver **estoque disponível**.
- Suporta "Multi-vendedor": Se um cliente adiciona na sacola 2 tomates do Vendedor A e 1 alface do Vendedor B, o `PedidoService` é inteligente o suficiente para "quebrar" essa reserva em 2 `Pedidos` distintos no banco de dados.
- **Notificações**: Emite eventos via **Expo Push Notifications** para o celular do vendedor assim que uma reserva é confirmada.

## 📍 Endereços (`enderecos/`)
Gestão de localização e pontos de coleta.
- Vinculado fortemente a usuários e vendedores.
- Lida com geolocalização e referências para facilitar entregas ou retiradas na feira.
