"""Funcoes de negocio para autenticacao e cadastro de usuarios."""

from fastapi import HTTPException, status

from src.app import db as banco


def buscar_usuario_por_email(user_email: str):
    """Busca um usuario pelo email."""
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


def autenticar_usuario(email: str, password: str):
    """Autentica um usuario usando email e senha."""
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


def cadastrar_usuario(nome: str, email: str, senha: str):
    """Cria uma nova conta de usuario."""
    conexao = banco.obter_conexao_banco()
    cursor_busca = conexao.execute(
        "SELECT id, nome, email FROM usuarios WHERE email = ?",
        (email,),
    )
    usuario_existente = cursor_busca.fetchone()

    if usuario_existente:
        conexao.close()
        raise HTTPException(
            status_code=status.HTTP_409_CONFLICT,
            detail=f"User with email {email} already exists",
        )

    cursor_insercao = conexao.execute(
        """
        INSERT INTO usuarios (nome, email, senha)
        VALUES (?, ?, ?)
        """,
        (nome, email, senha),
    )
    conexao.commit()

    usuario_criado = {
        "id": cursor_insercao.lastrowid,
        "nome": nome,
        "email": email,
    }
    conexao.close()
    return usuario_criado
