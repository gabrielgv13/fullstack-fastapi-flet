"""Script de inicializacao do banco de dados.

Objetivo:
- Criar a tabela usuarios quando ela ainda nao existir.
- Inserir um usuario inicial para testes locais.

Uso de biblioteca:
- sqlite3.connect: abre o arquivo users.db.
- cursor.executescript: executa varios comandos SQL em uma chamada.
- connection.commit: persiste operacoes DDL e DML.
"""

import sqlite3

conexao = sqlite3.connect('users.db')
cursor_script = conexao.cursor()

cursor_script.executescript('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL,
        senha TEXT NOT NULL -- senha com hash
    );
    
    INSERT INTO usuarios (nome, email, senha) VALUES
        ('Alice', 'alice@gmail.com', '123');
''')

conexao.commit()
conexao.close()
