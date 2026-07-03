import sqlite3

def insert_user(nome: str, email: str, senha: str):
    conexao = sqlite3.connect('users.db')
    cursor = conexao.cursor()
    
    cursor.execute('''
        INSERT INTO usuarios (nome, email, senha)
        VALUES (?, ?, ?)
    ''', (nome, email, senha))
    
    conexao.commit()
    conexao.close()