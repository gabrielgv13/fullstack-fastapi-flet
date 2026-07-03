import sqlite3

def inserir_usuario(nome: str, email: str, senha: str):
    """Insere um registro de usuario na tabela usuarios.

    Logica aplicada:
    - Abre uma conexao SQLite com users.db.
    - Usa INSERT parametrizado com placeholders.
    - Persiste a transacao e fecha a conexao.

    Comportamento especifico da biblioteca:
    - O binding de placeholders do sqlite3 evita injecao de SQL por
      concatenacao de strings.
    """
    conexao = sqlite3.connect('users.db')
    cursor_insercao = conexao.cursor()
    
    cursor_insercao.execute('''
        INSERT INTO usuarios (nome, email, senha)
        VALUES (?, ?, ?)
    ''', (nome, email, senha))
    
    conexao.commit()
    conexao.close()