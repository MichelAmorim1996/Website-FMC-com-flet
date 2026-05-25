import flet as ft  
from components import configuracoes, views

def contato(page: ft.Page):
    config = configuracoes.Inicial()
    layout = views.Views()
    page.floating_action_button = config.whatsapp()
    #lista_motivo = ['Remoção para enventos', 'Consultas agendadas', 'Valores de remoção']


    # Campos do formulário
    nome_field = ft.TextField(label="Nome completo", width=400)
    #motivo = ft.TextField(label='Informe o motivo')
    email_field = ft.TextField(label="Email", width=400)
    mensagem_field = ft.TextField(label="Mensagem", multiline=True, width=400, height=150)

    # Função de envio com feedback visual
    def enviar_mensagem(e):
        nome = nome_field.value
        email = email_field.value
        mensagem = mensagem_field.value

        if not nome or not email or not mensagem:
            page.dialog = ft.AlertDialog(
                title=ft.Text("Campos obrigatórios"),
                content=ft.Text("Por favor, preencha todos os campos."),
                actions=[ft.TextButton("OK", on_click=lambda e: page.dialog.close())]
            )
        else:
            page.dialog = ft.AlertDialog(
                title=ft.Text("Mensagem enviada!"),
                content=ft.Text(f"Obrigado {nome}, nossa equipe entrará em contato em breve."),
                actions=[ft.TextButton("Fechar", on_click=lambda e: page.dialog.close())]
            )
        page.dialog.open = True
        page.update()

    def card_container(item1,item2,item3):
        ft.Card(
            content=ft.Container(
                content=ft.Column([
                    item1,
                    item2,
                    item3
                ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                padding=20
            )
        )

    # Cards de contato
    contatos = ft.Row(
        controls=[
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Image(src='whatsapp.png', height=40),
                        ft.Text("WhatsApp", weight=ft.FontWeight.BOLD),
                        ft.Text(f"{layout.contato}")
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    padding=20
                )
            ),
            ft.Card(
                content=ft.Container(
                    content=ft.Column([
                        ft.Icon(ft.Icons.EMAIL, color=ft.Colors.BLUE, size=40),
                        ft.Text("Email", weight=ft.FontWeight.BOLD),
                        ft.Text(f"{layout.email}")
                    ], horizontal_alignment=ft.CrossAxisAlignment.CENTER),
                    padding=20
                )
            ),
        ],
        alignment=ft.MainAxisAlignment.CENTER,
        spacing=20
    )

    # Formulário
    formulario =ft.Column(
        controls=[
            ft.Text("Solicite um orçamento:", size=24, weight=ft.FontWeight.BOLD, color=config.cor['verde'],),
            nome_field,
            email_field,
            mensagem_field,
            ft.Button(
                "Enviar",
                icon=ft.Icons.SEND,
                bgcolor=config.cor['verde'],
                color=ft.Colors.WHITE,
                on_click=enviar_mensagem
            ),
        ],
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        spacing=10,
    )
    
    
    

    return ft.Column(
        controls=[
            layout.header(page),
            ft.Divider(),
            ft.Text("Entre em contato conosco", size=24, weight=ft.FontWeight.BOLD, color=config.cor['verde'], text_align=ft.TextAlign.CENTER),
            ft.Text("Estamos disponíveis 24 horas por dia para emergências e dúvidas.\nUse os canais abaixo para falar com nossa equipe.", text_align=ft.TextAlign.CENTER),
            contatos,
            ft.Divider(),
            formulario,
            ft.Divider(),
            ft.Text("Nossa localização:", size=18, weight=ft.FontWeight.BOLD),
            layout.footer(page)
        ],
        spacing=20,
        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
        scroll='auto',
        expand=True
    )
