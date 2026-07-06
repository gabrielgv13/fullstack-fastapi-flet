"""Aplicacao unificada para servir API e UI Flet no mesmo servidor.

Este modulo publica:
- Rotas de API FastAPI (login, usuarios, signup).
- Aplicacao Flet montada na raiz para interface web.
"""

from fastapi import FastAPI
from flet.fastapi import app as flet_fastapi_app

from src.app.api import autenticar_usuario, buscar_usuario_por_email, cadastrar_usuario
from src.app.ui_login import montar_pagina_login
from src.app.ui_docs import montar_pagina_docs

app = FastAPI(title="FastAPI + Flet")


@app.get("/")
def index():
    """Exibe caminhos principais disponiveis na aplicacao."""
    return {
        "ui_login": "/ui/login",
        "ui_docs": "/ui/docs",
        "api_docs": "/docs",
        "health": "/health",
    }


@app.get("/health")
def health_check():
    """Endpoint basico de verificacao de disponibilidade."""
    return {"status": "ok"}


@app.get("/users/{user_email}")
def route_buscar_usuario_por_email(user_email: str):
    return buscar_usuario_por_email(user_email)


@app.post("/login")
def route_autenticar_usuario(email: str, password: str):
    return autenticar_usuario(email, password)


@app.post("/signup")
def route_cadastrar_usuario(nome: str, email: str, senha: str):
    return cadastrar_usuario(nome=nome, email=email, senha=senha)


# UIs Flet separadas em caminhos distintos.
app.mount("/ui/login", flet_fastapi_app(montar_pagina_login, proxy_path="/ui/login"))
app.mount("/ui/docs", flet_fastapi_app(montar_pagina_docs, proxy_path="/ui/docs"))
