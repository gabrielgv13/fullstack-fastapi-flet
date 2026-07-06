"""Interface de login construida com Flet."""

import flet as ft


def montar_pagina_login(pagina: ft.Page):
    """Monta e renderiza a pagina de login."""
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
                        controls=[
                            campo_email := ft.TextField(
                                value="", text_align=ft.TextAlign.LEFT, width=200
                            ),
                            campo_senha := ft.TextField(
                                value="", text_align=ft.TextAlign.LEFT, width=200
                            ),
                            ft.ElevatedButton(
                                "Submit",
                                on_click=lambda _: print(
                                    f"Email: {campo_email.value}, Password: {campo_senha.value}"
                                ),
                                width=200,
                            ),
                        ],
                    )
                ],
            ),
        ),
    )


if __name__ == "__main__":
    ft.app(target=montar_pagina_login, port=8550)
