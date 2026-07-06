"""Helper de conexao com banco de dados SQLite."""

import sqlite3


def obter_conexao_banco():
    """Cria e retorna uma conexao SQLite configurada."""
    conexao = sqlite3.connect("users.db")
    conexao.row_factory = sqlite3.Row
    return conexao
