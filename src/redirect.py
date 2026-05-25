import flet as ft
from components import configuracoes, views

def redirect(page: ft.Page):
    config = configuracoes.Inicial()
    layout = views.Views()
    image1 = ft.Image(
        src="icon.png",
        fit=ft.BoxFit.COVER,
        height=120
    )

    def itens():
        return ft.Column([
            ft.Row([image1],alignment='center'),
            ft.Row([
                ft.Text("Página não existe !!!", size=36, color=config.cor['vermelho'], weight='bold'), 
                ft.Button(ft.Text('Voltar ao Início',weight='bold',size=36), icon=ft.Icons.ARROW_BACK, color=config.cor['verde'], on_click=lambda e: page.go('/home'))],
            alignment='center',
            spacing=30)  


        ])
                

    container_redirect = ft.Column(
        controls=[ 
            layout.header(page),
            itens()


    ])

    return container_redirect 