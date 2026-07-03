import flet as ft
from fastapi import FastAPI
import sqlite3

app = FastAPI()

def main(page: ft.Page):
    page.title = "Application"
    
    page.add(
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
                        input_email := ft.TextField(value="", text_align=ft.TextAlign.LEFT, width=200),
                        input_password := ft.TextField(value="", text_align=ft.TextAlign.LEFT, width=200),
                        send_all := ft.ElevatedButton(
                            "Submit",
                            on_click=lambda e: print(f"Email: {input_email.value}, Password: {input_password.value}"),
                            width=200
                            )
                        ]
                    )
                ]
            )
        ),
    )

ft.app(target=main, port=8550)