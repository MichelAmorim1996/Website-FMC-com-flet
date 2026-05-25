import flet as ft
import smtplib
from email.mime.text import MIMEText
from components import configuracoes, views

def form(page):
    config = configuracoes.Inicial()
    layout = views.Views()
    name_field = ft.TextField(label="Nome", autofocus=True)
    email_field = ft.TextField(label="Email", keyboard_type=ft.KeyboardType.EMAIL)
    message_field = ft.TextField(label="Mensagem", multiline=True, min_lines=3)

    def send_email(e):
        name = name_field.value
        email = email_field.value
        message = message_field.value

        body = f"Nome: {name}\nEmail: {email}\nMensagem:\n{message}"
        msg = MIMEText(body)
        msg["Subject"] = "Novo contato via formulário"
        msg["From"] = "seuemail@dominio.com"
        msg["To"] = "miche"

        try:
            with smtplib.SMTP_SSL("smtp.gmail.com", 465) as server:
                server.login("seuemail@dominio.com", "sua_senha_ou_token")
                server.send_message(msg)
            e.control.page.show_dialog(ft.SnackBar(ft.Text(f"Mensagem enviada")))
            name_field.value = ''
            email_field.value = ''
            message_field.value = ''
        except Exception as ex:
            e.control.page.show_dialog(ft.SnackBar(ft.Text(f"Hello")))
            page.update()

    return ft.Column(
        controls=[
            
            layout.header(page),
            ft.Divider(),
            ft.Text('Cotação de Eventos', color=config.cor['verde'], weight='bold', size= 36),
            name_field,
            email_field,
            message_field,
            ft.Button("Enviar", on_click=lambda e: send_email),
        ],alignment='center',
        scroll="auto",
     
    )
