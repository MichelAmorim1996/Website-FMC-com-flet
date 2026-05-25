import flet as ft
from components import configuracoes, views


def main(page: ft.Page):
    config = configuracoes.Inicial()
    layout = views.Views()
    return ft.Column(
        controls=[
            layout.header(page),
            ft.Divider(),
            ft.Text('Trabalhe com a FMC', size=34, color=config.cor['verde'], weight='bold'),
            ft.TextField(label='Informe seu Nome'),
            ft.TextField(label='Telefone Atualizado (Whatsapp)'),
            ft.TextField(label='Fale um pouco de você'),
            ft.Button('Enviar'),
            layout.footer(page)
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll='auto',
        expand=True
    )