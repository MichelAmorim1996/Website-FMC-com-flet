import flet as ft
class Inicial:
    def __init__(self):
        self.contato = '5511912369133'
        self.cor = {
            'verde': '#289484',
            'verde_wpp': "#03A533",
            'gradient':"#0A3D62",
            'verde_escuro': '#0A690E',
            'vermelho': '#d33438',
            'whatsapp': "#25D366",
            'facebook': "#1877F2",
            'instagram': "#E1306C",
            'sombra': ft.Colors.BLACK_12,
        }

        self.cursor = {
            'click': ft.MouseCursor.CLICK}
        self.imgrating = [
                'rating1.png','rating2.png','rating3.png',
                'rating4.png','rating5.png','rating6.png','rating7.png'
            ]


        self.texto = {
            'whatsapp1': f'https://api.whatsapp.com/send/?phone={self.contato}&text=Ol%C3%A1+FMC%21+Estou+entrando+em+contato+atrav%C3%A9s+do+site.&type=phone_number&app_absent=0',
            'whatsapp2': f'http://api.whatsapp.com/send/?phone={self.contato}&text=Ol%C3%A1+FMC%21+Estou+entrando+em+contato+atrav%C3%A9s+do+site.+Gostaria+de+solicitar+um+Or%C3%A7amento.&type=phone_number&app_absent=0',
            'bannertxt1': "ATENDIMENTO DE URGÊNCIA / EMERGÊNCIA 24h",
            'bannertxt2': "Remoção hospitalar com rapidez e segurança",
            
            }
        
    def rating(self, imagens=None):
        if imagens is None:
            lista_imagens = ft.Row(
                controls=[ft.Image(src=item, border_radius=20) for item in self.imgrating],
                scroll='auto',
                spacing=10,
                alignment=ft.MainAxisAlignment.START,
            )

        return ft.Container(
            content=lista_imagens,
            height=587,
            padding=10,
            shadow=[
                ft.BoxShadow(
                    blur_radius=30,
                    color=self.cor['verde'],   # verde principal
                    offset=ft.Offset(0, 6),
                ),
                ft.BoxShadow(
                    blur_radius=60,
                    color=ft.Colors.GREY_50,   
                    offset=ft.Offset(0, 4),
                ),
            ],
        )
    #colors=["#289484", "#0A3D62"],
    def whatsapp(self):
        address = self.texto['whatsapp1']
        
        return ft.FloatingActionButton(
            content=ft.Image(
                src="whatsapp.png",
                width=50,
                height=50,
            ),
            margin=10,
            width=80,
            height=80,
            bgcolor=self.cor['verde_wpp'],
            url=address,
        mouse_cursor=self.cursor['click']
    )


    def footer(self, page: ft.Page):
        def icone(imagem, cor , rede, link):
            return  ft.IconButton(
                icon=ft.Image(
                    src=imagem, width=36, height=36),
                    mouse_cursor=ft.MouseCursor.CLICK,
                    icon_color=cor,
                    tooltip=rede,
                    url=link)
        
        def texto(texto, tamanho, cor):
            if tamanho == 14 or 12:
                fonte = ft.FontWeight.NORMAL
            

            else:
                fonte = ft.FontWeight.BOLD

            return ft.Text(
                texto, 
                size=tamanho,
                weight=fonte, 
                color=cor)

        container_footer = ft.Container(
            content=ft.Column(
                controls=[
                    ft.Row([ft.Image(src='icon.png')],alignment='start'),
                    texto("Emergência: (11) 98606-4829", 16, self.cor['vermelho']),
                    texto("Endereço: São Paulo/SP", 14, ft.Colors.WHITE),
                    texto("Email: atendimento@ambulanciafmc.com.br", 14, ft.Colors.WHITE),
                    ft.Row(
                        controls=[
                            icone("whatsapp.png", self.cor['whatsapp'], "WhatsApp", "https://wa.me/5511986064829"),
                            icone("facebook.png", self.cor['facebook'], "Facebook", "https://www.facebook.com/profile.php?id=100090244066006&mibextid=ZbWKwL"),
                            icone("instagram.png", self.cor['instagram'], "Instagram", "https://www.instagram.com/fmcemergencias?utm_source=qr&igsh=MWNxZjd2emEzdmt5MA=="
                            ),
                        ],
                        alignment=ft.MainAxisAlignment.CENTER,
                    ),

                    # Direitos e CNPJ
                    ft.Column(
                        controls=[
                            texto("© 2026 FMC EMERGÊNCIAS MÉDICAS. Todos os direitos reservados", 12, ft.Colors.WHITE),
                            texto("design por bpgstore", 12, ft.Colors.WHITE),
                            texto("CNPJ: 39.944.908/0001-99", 12, ft.Colors.WHITE),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN
                    )
                ],
                spacing=10,
                alignment=ft.MainAxisAlignment.CENTER,
            ),
            # Gradiente moderno verde → azul profundo
            gradient=ft.LinearGradient(
                begin=ft.Alignment.TOP_CENTER,
                end=ft.Alignment.BOTTOM_CENTER,
                colors=[self.cor['verde'], "#0A3D62"],
            ),
            padding=20,
            alignment=ft.Alignment.CENTER,
            width=page.width,
        )

        def on_resize(e):
            stack.width = page.width
            page.update()

        page.on_resize = on_resize

        # Footer fixo no rodapé
        
        stack = ft.Stack(
            controls=[
                ft.Container(
                    content=container_footer,
                    bottom=0,
                    left=0,
                    right=0,
                )
            ],
            expand=True,
            width=page.width,
            height=600,
            col={"xs": 6, "sm": 6, "md": 6, "lg": 12, "xl": 12}
        )

        
        return stack
