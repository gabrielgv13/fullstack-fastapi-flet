"""Interface de login construida com Flet.

Bibliotecas e logica aplicada:
- flet: controles de interface declarativos e tratamento de eventos.
"""

import flet as ft

def montar_pagina_login(pagina: ft.Page):
    """Monta e renderiza a pagina de login.

    Logica aplicada:
    - Configura o titulo da pagina.
    - Monta um layout centralizado com Container, Row e Column.
    - Captura email e senha por meio dos controles TextField.
    - Trata o clique do botao imprimindo os valores coletados na saida padrao.

    Comportamento especifico da biblioteca:
    - O Flet injeta a pagina em tempo de execucao quando ft.app inicia.
    - on_click recebe um objeto de evento do sistema de eventos do Flet.
    """
    pagina.title = "Application"
    
    pagina.add(
        ft.Container(
            padding=20,
            expand=True,
            content=ft.Row(
                alignment=ft.MainAxisAlignment.END,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
                expand=True,
                controls=[
                    ft.Column(
                        alignment=ft.MainAxisAlignment.CENTER, 
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls = [
                        campo_email := ft.TextField(value="", text_align=ft.TextAlign.LEFT, width=200),
                        campo_senha := ft.TextField(value="", text_align=ft.TextAlign.LEFT, width=200),
                        botao_enviar := ft.ElevatedButton(
                            "Submit",
                            on_click=lambda evento: print(f"Email: {campo_email.value}, Password: {campo_senha.value}"),
                            width=200
                            )
                        ]
                    )
                ]
            )
        ),
    )

ft.app(target=montar_pagina_login, port=8550)