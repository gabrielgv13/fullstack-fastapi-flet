"""Helper de conexao com banco de dados.

Este modulo centraliza a criacao da conexao SQLite usada pelas rotas da API.

Bibliotecas e logica aplicada:
- sqlite3.connect: abre um banco SQLite baseado em arquivo.
- sqlite3.Row: permite acesso aos resultados por nome de coluna.
"""

import sqlite3

def obter_conexao_banco():
    """Cria e retorna uma conexao SQLite configurada.

    Logica aplicada:
    - Conecta ao arquivo users.db no diretorio de trabalho atual.
    - Define row_factory como sqlite3.Row para suportar acessos como row["email"].

    Retorna:
        sqlite3.Connection: Conexao aberta e pronta para operacoes SQL.
    """
    conexao = sqlite3.connect("users.db")
    conexao.row_factory = sqlite3.Row
    return conexao