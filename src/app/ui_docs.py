"""Interface de documentacao construida com Flet."""

from pathlib import Path

import flet as ft


def _listar_arquivos_documentacao():
    """Retorna arquivos de documentacao que podem ser exibidos na UI."""
    raiz_projeto = Path(__file__).resolve().parents[2]
    docs_dir = raiz_projeto / "docs"

    arquivos = []
    readme = raiz_projeto / "README.md"
    if readme.exists():
        arquivos.append(readme)

    if docs_dir.exists():
        arquivos.extend(sorted(docs_dir.glob("*.md")))

    return arquivos


def montar_pagina_docs(pagina: ft.Page):
    """Monta e renderiza um visualizador simples de documentacao em Markdown."""
    pagina.title = "Project Documentation"
    pagina.padding = 20

    raiz_projeto = Path(__file__).resolve().parents[2]
    arquivos_docs = _listar_arquivos_documentacao()
    mapa_arquivos = {
        str(caminho.relative_to(raiz_projeto)): caminho for caminho in arquivos_docs
    }

    campo_status = ft.Text(color=ft.colors.RED_400)
    seletor_arquivo = ft.Dropdown(
        width=560,
        label="Arquivo",
        options=[ft.dropdown.Option(chave) for chave in mapa_arquivos.keys()],
    )
    conteudo_markdown = ft.Markdown(
        value="",
        selectable=True,
        extension_set=ft.MarkdownExtensionSet.GITHUB_WEB,
    )

    area_documento = ft.Container(
        expand=True,
        padding=12,
        border=ft.border.all(1, ft.colors.OUTLINE_VARIANT),
        border_radius=8,
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            controls=[conteudo_markdown],
        ),
    )

    def carregar_arquivo(chave_arquivo: str):
        caminho_arquivo = mapa_arquivos.get(chave_arquivo)
        if not caminho_arquivo:
            conteudo_markdown.value = ""
            campo_status.value = "No documentation file found."
            return

        try:
            conteudo_markdown.value = caminho_arquivo.read_text(encoding="utf-8")
            campo_status.value = ""
        except OSError as erro:
            conteudo_markdown.value = ""
            campo_status.value = f"Unable to read file: {erro}"

    def ao_trocar_arquivo(_):
        carregar_arquivo(seletor_arquivo.value)
        pagina.update()

    seletor_arquivo.on_change = ao_trocar_arquivo

    if mapa_arquivos:
        primeira_chave = next(iter(mapa_arquivos))
        seletor_arquivo.value = primeira_chave
        carregar_arquivo(primeira_chave)
    else:
        campo_status.value = "No Markdown documentation files found in project."

    pagina.add(
        ft.Column(
            expand=True,
            controls=[
                ft.Text("Project docs viewer", size=22, weight=ft.FontWeight.W_600),
                ft.Text("Select a file to render as Markdown."),
                seletor_arquivo,
                campo_status,
                area_documento,
            ],
        )
    )


if __name__ == "__main__":
    ft.app(target=montar_pagina_docs, port=8550)
