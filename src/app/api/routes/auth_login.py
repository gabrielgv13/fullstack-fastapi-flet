"""Rotas de autenticacao.

Este modulo expoe endpoints HTTP com FastAPI e interage com SQLite
por meio do helper compartilhado de conexao.

Bibliotecas e logica aplicada:
- fastapi.FastAPI: cria a aplicacao ASGI e o registro de rotas.
- fastapi.HTTPException: retorna erros HTTP estruturados.
- fastapi.status: usa constantes explicitas de status HTTP.
- sqlite3 (via conn_db): executa consultas SQL parametrizadas.
"""

from fastapi import FastAPI, HTTPException, status
from src.app.core.db import conn_db as banco

app = FastAPI(title="Authentication API")


@app.get("/users/{user_email}")
def buscar_usuario_por_email(user_email: str):
    """Busca um usuario pelo email.

    Logica aplicada:
    - Abre uma conexao com o banco usando o helper compartilhado.
    - Executa uma consulta SELECT parametrizada na tabela usuarios.
    - Retorna 404 quando nenhum registro e encontrado.
    - Converte sqlite3.Row em dict para serializacao JSON.

    Comportamento especifico da biblioteca:
    - FastAPI mapeia esta funcao para GET /users/{user_email}.
    - HTTPException produz um corpo de erro em JSON e um status HTTP.
    - O binding parametrizado (?) no SQLite evita injecao de SQL por
      interpolacao direta de string.
    """
    conexao = banco.obter_conexao_banco()
    cursor_consulta = conexao.execute(
        "SELECT id, nome, email FROM usuarios WHERE email = ?",
        (user_email,),
    )
    usuario_encontrado = cursor_consulta.fetchone()
    conexao.close()

    if not usuario_encontrado:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail=f"User with email {user_email} doesn't exist",
        )
    return dict(usuario_encontrado)


@app.post("/login")
def autenticar_usuario(email: str, password: str):
    """Autentica um usuario usando email e senha.

    Logica aplicada:
    - Busca o usuario pelo email na tabela usuarios.
    - Valida as credenciais na camada da aplicacao.
    - Retorna 401 para credenciais invalidas.
    - Remove o campo senha antes de devolver a resposta.

    Comportamento especifico da biblioteca:
    - FastAPI mapeia esta funcao para POST /login.
    - status.HTTP_401_UNAUTHORIZED documenta e padroniza falhas de autenticacao.
    """
    conexao = banco.obter_conexao_banco()
    cursor_consulta = conexao.execute(
        "SELECT id, nome, email, senha FROM usuarios WHERE email = ?",
        (email,),
    )
    usuario_encontrado = cursor_consulta.fetchone()
    conexao.close()

    if not usuario_encontrado or usuario_encontrado["senha"] != password:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid email or password",
        )

    dados_usuario = dict(usuario_encontrado)
    dados_usuario.pop("senha", None)
    return dados_usuario
