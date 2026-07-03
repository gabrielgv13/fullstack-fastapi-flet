import sqlite3

conexao = sqlite3.connect('users.db')
cursor = conexao.cursor()

cursor.executescript('''
    CREATE TABLE IF NOT EXISTS usuarios (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        nome TEXT NOT NULL,
        email TEXT NOT NULL,
        senha TEXT NOT NULL --hashed password
    );
    
    INSERT INTO usuarios (nome, email, senha) VALUES
        ('Alice', 'alice@gmail.com', '123');
''')

conexao.commit()
conexao.close()
