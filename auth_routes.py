import os
from datetime import datetime, timedelta, timezone
from typing import Optional
from fastapi import APIRouter, Depends, HTTPException, Header
from fastapi.security import OAuth2PasswordRequestForm
from jose import jwt, JWTError
from pydantic import BaseModel, EmailStr
from sqlalchemy.orm import Session
from models import Usuario
from dependencias import pegar_sessao, verificar_token
from security import bcrypt_context
from schemas import UsuarioSchema, LoginSchema
from main import ALGORITHM, ACCESS_TOKEN_EXPIRE_MINUTES, SECRET_KEY
from dotenv import load_dotenv

load_dotenv()

auth_router = APIRouter(prefix="/auth", tags=["auth"])

  # --- FUNÇÕES AUXILIARES ---

def criar_token(usuario_id, duracao_token=timedelta(ACCESS_TOKEN_EXPIRE_MINUTES)):
      """Gera um token JWT para autenticação."""
      data_expiracao = datetime.now(timezone.utc) + duracao_token
      info = {"sub": str(usuario_id), "exp": data_expiracao}
      jwt_codificado = jwt.encode(info, SECRET_KEY, ALGORITHM)
      return jwt_codificado

def autenticar_usuario(email, senha, session):
    """Verifica se as credenciais de login são válidas."""
    usuario = session.query(Usuario).filter(Usuario.email == email).first()
    if not usuario:
          return False
    if not bcrypt_context.verify(senha, usuario.senha):
          return False
    return usuario

  # --- ROTAS ---

@auth_router.get("/")
async def home():
      return {
          "mensagem": "Você acessou a rota padrão de autenticação",
          "autenticação": False
      }

@auth_router.post("/criar_conta")
async def criar_conta(
      dados: UsuarioSchema,
      session: Session = Depends(pegar_sessao),
      x_admin_token: Optional[str] = Header(None) # Captura o token do cabeçalho da requisição
  ):

      # 1. Verifica se o email já está cadastrado
      usuario_existente = session.query(Usuario).filter(Usuario.email==dados.email).first()
      if usuario_existente:
          raise HTTPException(status_code=400, detail="Já existe usuário com esse email")

      # 2. Criptografa a senha
      senha_criptografada = bcrypt_context.hash(dados.senha)

      # 3. Lógica de Segurança para Admin
      TOKEN_SECRETO = os.getenv("ADMIN_TOKEN")

     # Lógica de segurança: valida o token do header contra o do .env
      valor_admin = dados.admin if (x_admin_token and TOKEN_SECRETO and x_admin_token.strip() == TOKEN_SECRETO.strip()) else False

      # 4. Criação do usuário no Banco de Dados
      novo_usuario = Usuario(
          nome=dados.nome,
          email=dados.email,
          senha=senha_criptografada,
          ativo=dados.ativo,
          admin=valor_admin
      )

      session.add(novo_usuario)
      session.commit()

      return {"mensagem": f"Usuário {dados.email} cadastrado com sucesso!"}

# Permita a entrada de usuario no sistema, e armazena no banco de dados
@auth_router.post("/login")
async def login(login_schema: LoginSchema, session: Session = Depends(pegar_sessao)):
      usuario = autenticar_usuario(login_schema.email,
  login_schema.senha, session)
      if not usuario:
          raise HTTPException(status_code=404, detail="Usuário não encontrado ou credenciais inválidas")

      access_token = criar_token(usuario.id)
      refresh_token = criar_token(usuario.id,
  duracao_token=timedelta(hours=24))

      return {
          "access_token": access_token,
          "refresh_token": refresh_token,
          "token_type": "Bearer"
      }

@auth_router.post("/login-form")
async def login_form(
      dados_formulario: OAuth2PasswordRequestForm = Depends(),
      session: Session = Depends(pegar_sessao)
  ):
      usuario = autenticar_usuario(dados_formulario.username, dados_formulario.password, session)
      if not usuario:
          raise HTTPException(status_code=404, detail="Usuário não encontrado ou credenciais inválidas")

      access_token = criar_token(usuario.id)
      return {
          "access_token": access_token,
          "token_type": "Bearer"
      }

@auth_router.post("/refresh")
async def use_refresh_token(usuario: Usuario = Depends(verificar_token)):
      access_token = criar_token(usuario.id)
      return {
          "access_token": access_token,
          "token_type": "Bearer"
      }

# Rota para excluir contas, Temporariamente 

"""@auth_router.delete("/deletar_conta/{email}")
async def deletar_conta(email: str, session: Session = Depends(pegar_sessao), usuario_atual: Usuario = Depends(verificar_token)):  

     # 1. Verificação de Segurança: Só admin apaga conta
      if not usuario_atual or not usuario_atual.admin:
          raise HTTPException(status_code=403, detail="Apenas administradores podem excluir contas")

      # 2. Busca o usuário que será apagado
      usuario_alvo = session.query(Usuario).filter(Usuario.email == email).first()

      # 3. Verifica se o usuário a ser apagado existe
      if not usuario_alvo:
          raise HTTPException(status_code=404, detail="Usuário não encontrado")

      # 4. Deleta e salva no banco
      session.delete(usuario_alvo)
      session.commit() """ 