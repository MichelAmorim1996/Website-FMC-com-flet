import flet as ft
from components import configuracoes, views


def services(page):
    config = configuracoes.Inicial()
    layout = views.Views()
    page.floating_action_button = config.whatsapp()
    




    
    
    return ft.Column(
        controls=[
            layout.header(page),
            ft.Divider(),
            layout.servicos(page),
            layout.footer(page)
        ],
        scroll='auto',
        expand=True
    )
