import flet as ft
import home, servicos, sobre, contato , trabalhe, form1, redirect
def main(page: ft.Page):
    page.theme_mode = 'light'
    page.title = 'FMC | AMBULÂNCIAS PARTICULARES 11 91236-9133'
    
    def route_change(e: ft.RouteChangeEvent):
        page.controls.clear()
        conteudo = None

        if e.route == "/" or e.route == "/home":
            conteudo = home.home(page)
        elif e.route == "/services":
            conteudo = servicos.services(page)
        elif e.route == "/form1":
            conteudo = form1.form(page)
        elif e.route  == "/about":
            conteudo = sobre.sobre(page)
        elif e.route == "/contact":
            conteudo = contato.contato(page)
        elif e.route == "/work":
            conteudo = trabalhe.main(page)

        else:
            conteudo = redirect.redirect(page)

        page.add(
            ft.Column(
                expand=True,
                controls=[  
                    ft.Container(
                        expand=True,   
                        content=conteudo,
                    )
                ]
            )
        )

        page.update()

    page.on_route_change = route_change
    page.go("/home") 

ft.run(main, view=ft.AppView.WEB_BROWSER, assets_dir="assets")
