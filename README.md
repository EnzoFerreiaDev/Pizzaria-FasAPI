# 🍕 Pizzaria FastAPI

API REST desenvolvida em Python com FastAPI para gerenciamento de usuários e pedidos de uma pizzaria. O projeto implementa autenticação com JWT, controle de permissões e persistência de dados utilizando SQLite e SQLAlchemy.

## 🚀 Tecnologias utilizadas

- **Python** — linguagem principal.
- **FastAPI** — framework para desenvolvimento da API.
- **Uvicorn** — servidor ASGI.
- **SQLAlchemy** — ORM para comunicação com o banco de dados.
- **SQLite** — banco de dados relacional.
- **Alembic** — gerenciamento de migrações do banco de dados.
- **Pydantic** — validação e estruturação de dados.
- **JWT (python-jose)** — autenticação baseada em tokens.
- **Passlib e bcrypt** — hash e verificação de senhas.
- **python-dotenv** — gerenciamento de variáveis de ambiente.

## ⚙️ Funcionalidades

### Autenticação e usuários
- Cadastro de usuários.
- Verificação de e-mails já cadastrados.
- Criptografia de senhas utilizando bcrypt.
- Login com geração de tokens JWT.
- Renovação de token de acesso.
- Controle de permissões de administrador.
- Proteção de rotas por autenticação.

### Gerenciamento de pedidos
- Criação de pedidos.
- Consulta de pedidos individuais.
- Listagem dos pedidos do usuário autenticado.
- Listagem geral de pedidos para administradores.
- Cancelamento e finalização de pedidos.
- Adição e remoção de itens.

### Itens e valores
- Registro de sabor e tamanho.
- Definição da quantidade de itens.
- Armazenamento do preço unitário.
- Cálculo do valor total do pedido.

## 📁 Estrutura do projeto

```text
Pizzaria-FastAPI/
│
├── alembic/
│   ├── versions/
│   └── env.py
│
├── auth_routes.py
├── order_routes.py
├── dependencias.py
├── main.py
├── models.py
├── schemas.py
├── security.py
├── alembic.ini
├── banco.db
├── .env
└── .gitignore
```

## 🛠️ Instalação e execução

### 1. Clone o repositório

```bash
git clone https://github.com/SEU-USUARIO/Pizzaria-FastAPI.git
```

### 2. Entre na pasta do projeto

```bash
cd Pizzaria-FastAPI
```

### 3. Crie um ambiente virtual

```bash
python -m venv .venv
```

### 4. Ative o ambiente virtual

Windows PowerShell:

```powershell
.\.venv\Scripts\Activate.ps1
```

### 5. Instale as dependências

```bash
python -m pip install fastapi uvicorn sqlalchemy sqlalchemy-utils alembic pydantic python-jose passlib bcrypt python-dotenv email-validator
```

### 6. Configure as variáveis de ambiente

Crie um arquivo `.env` na raiz do projeto:

```env
SECRET_KEY=sua_chave_secreta
ALGORITHM=HS256
ACCESS_TOKEN_EXPIRE_MINUTES=30
ADMIN_TOKEN=seu_token_administrativo
```

**Importante:** utilize valores próprios e seguros para as chaves. Não compartilhe seu arquivo `.env` nem publique credenciais no GitHub.

### 7. Execute as migrações

```bash
alembic upgrade head
```

### 8. Inicie a API

```bash
uvicorn main:app --reload
```

A API estará disponível localmente em:

```text
http://127.0.0.1:8000
```

## 📚 Documentação da API

O FastAPI disponibiliza documentação interativa automaticamente.

- **Swagger UI:** http://127.0.0.1:8000/docs
- **ReDoc:** http://127.0.0.1:8000/redoc

Pela documentação, é possível visualizar os endpoints e testar as requisições.

## 🔐 Autenticação

As rotas de pedidos exigem autenticação por token Bearer.

Após realizar o login, utilize o token de acesso no campo de autenticação da documentação Swagger.

## 🗄️ Banco de dados

O projeto utiliza SQLite com SQLAlchemy para persistência dos dados.

As principais entidades são:

- `Usuario`: armazena os dados dos usuários.
- `Pedido`: representa os pedidos realizados.
- `ItemPedido`: armazena os itens associados a cada pedido.

As alterações na estrutura do banco são gerenciadas pelo Alembic.

## 📌 Status do projeto

Projeto em desenvolvimento, com foco no aprendizado e aplicação prática de desenvolvimento backend utilizando Python e FastAPI.

Funcionalidades e melhorias de segurança continuam em evolução.
