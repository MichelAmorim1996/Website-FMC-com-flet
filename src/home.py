import flet as ft
from components import configuracoes, views

def home(page):
    config = configuracoes.Inicial()
    layout = views.Views()
    page.floating_action_button = config.whatsapp()

    def text_home(texto, cor):
        return ft.Container(
            ft.Text(
                texto,
                size=30,
                font_family="Open Sans",
                weight=ft.FontWeight.BOLD, 
                text_align=ft.TextAlign.CENTER,
                color=cor
                ))
    
    informacoes = ft.Column(
        controls=[
            ft.Container(
                content=ft.Column(
                    controls=[
                        text_home("Nossas ambulâncias oferecem segurança, cuidado e conforto durante o trajeto.", config.cor['verde']),
                        text_home("O paciente é monitorado e acompanhado pela equipe composta por motorista-socorrista e enfermeiro(a).",config.cor['verde']),
                        text_home("Somos prestigiados por nossos clientes:", config.cor['verde_escuro']),
                    ],

                    spacing=10
                ),
                padding=10,
                alignment=ft.Alignment.CENTER,
                shadow=ft.BoxShadow(
                        blur_radius=20,
                        color=ft.Colors.BLACK_12,
                        offset=ft.Offset(0,4)
                    ),
            )
        ]
        )
    # Empilha tudo em uma coluna
    return ft.Column(
        controls=[
            #button.whatsapp(page),
            layout.header(page),
            ft.Divider(),
            layout.carrossel(page),
            layout.icone_contato(),
            layout.banner(),
            informacoes,
            ft.Divider(color='white'),
            config.rating(),
            layout.footer(page)
        ],
        scroll='auto',
        expand=True
    )
