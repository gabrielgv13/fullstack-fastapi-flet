from fastapi import Body, FastAPI, HTTPException, status
from src.app.core.db import conn_db as banco

app = FastAPI(title="Authentication API")


@app.post("/signup", status_code=status.HTTP_201_CREATED)
def cadastrar_usuario(
    nome: str = Body(...),
    email: str = Body(...),
    senha: str = Body(...),
):
    """Cria uma nova conta de usuario.

    Logica aplicada:
    - Recebe os dados de cadastro no corpo da requisicao.
    - Verifica se o email ja esta cadastrado.
    - Insere o novo usuario com SQL parametrizado.
    - Retorna o usuario criado sem expor a senha.
    """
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