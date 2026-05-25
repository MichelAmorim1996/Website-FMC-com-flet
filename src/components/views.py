import flet as ft
import asyncio
from components import configuracoes

class Views:
    def __init__(self ):


        self.contato = '(11) 91236-9133'
        self.email = 'atendimento@fmcemergencias.com.br'
        self.config = configuracoes.Inicial()
        self.cursor = self.config.cursor['click']
        self.logo = "icon.png"
        self.imagens = [
            "14.jpeg",
            "6.jpeg",
            "26.jpeg",
            "vtrrside.jpeg",
        ]

        self.index = 0 
        self.indicadores = ft.Row(alignment=ft.MainAxisAlignment.CENTER)

    def footer(self, page):
            
            def icone(imagem, cor , rede, link):
                return  ft.IconButton(
                    icon=ft.Image(
                        src=imagem, width=36, height=36),
                        mouse_cursor=self.cursor,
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
                        ft.Image(src=self.logo),
                        ft.Text(f"Emergência: {self.contato}", size=16, color='white', weight='bold'),
                        texto("Endereço: São Paulo/SP", 14, ft.Colors.WHITE),
                        texto(f"Email: {self.email}", 14, ft.Colors.WHITE),
                        ft.Row(
                            controls=[
                                icone("whatsapp.png", self.config.cor['whatsapp'], "WhatsApp", f"https://wa.me/{self.config.contato}"),
                                icone("facebook.png", self.config.cor['facebook'], "Facebook", "https://www.facebook.com/profile.php?id=100090244066006&mibextid=ZbWKwL"),
                                icone("instagram.png", self.config.cor['instagram'], "Instagram", "https://www.instagram.com/fmcemergencias?utm_source=qr&igsh=MWNxZjd2emEzdmt5MA=="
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
                    colors=[self.config.cor['verde'], self.config.cor['gradient']],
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
    
    def header(self, page: ft.Page):
        config = self.config
        
        def container_menu(texto, rota):
            return ft.Container(
                content=ft.Text(
                    texto,
                    size=20,
                    weight=ft.FontWeight.W_700,
                    color=config.cor['verde'],
                
                ),
                on_click=lambda e: page.go(rota),
                ink=True,
                padding=10,
                border_radius=20,
                shadow=ft.BoxShadow(
                blur_radius=20,
                color=config.cor['sombra'],
                offset=ft.Offset(0,6)
            )
            )

        # abrir drawer
        async def open_menu(e):
            await page.show_end_drawer()


        # drawer à direita
        page.end_drawer = ft.NavigationDrawer(
            bgcolor=ft.Colors.with_opacity(0.8, "#1f1f1f"),
            elevation=20,
            indicator_color=config.cor['verde'],
            controls=[
                ft.Container(
                    padding=20,
                    content=ft.Text(
                        "Ambulâncias FMC",
                        size=22,
                        weight=ft.FontWeight.BOLD,
                        color= config.cor['vermelho']
                    )
                ),

                ft.Divider(),

                container_menu("Início", "/home"),
                container_menu("Serviços", "/services"),
                container_menu("Quem Somos", "/about"),
                container_menu("Contato", "/contact"),
                container_menu("Trabalhe Conosco", "/work"),
            ]
        )

        return ft.Container(
            shadow=ft.BoxShadow(
                blur_radius=20,
                color=config.cor['sombra'],
                offset=ft.Offset(0,4)
            ),
            bgcolor=ft.Colors.WHITE_38,
            padding=15,
            border_radius=10,
            content=ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        content=ft.Image(src=self.logo, width=40),
                        col={"xs": 6, "sm": 3, "md": 2},
                        on_click=lambda e: page.go("/home"),
                    ),

                    # MENU DESKTOP
                    ft.Row(
                        controls=[
                            container_menu("Início", "/home"),
                            container_menu("Serviços", "/services"),
                            container_menu("Quem Somos", "/about"),
                            container_menu("Contato", "/contact"),
                            container_menu("Trabalhe Conosco", "/work"),
                        ],
                        alignment=ft.MainAxisAlignment.SPACE_EVENLY,
                        col={"xs": 0, "sm": 9, "md": 10},
                    ),
                    ft.Container(
                        content=ft.Icon(
                            ft.Icons.MENU, size=70, color=config.cor['verde']),
                        col={"xs": 3, "sm": 0, "md": 0},
                        shadow=ft.BoxShadow(
                            blur_radius=20,
                            color=config.cor['sombra'],
                            offset=ft.Offset(0,4)
                        ),
                        padding=10,
                        ink=True,
                        border_radius=20,
                        on_click=open_menu,

                    ),


                ],
                alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                vertical_alignment=ft.CrossAxisAlignment.CENTER,
            ),
        )
    
    def carrossel(self, page):

        imagens = self.imagens

        index = 0

        # =========================================
        # FUNÇÃO RESPONSIVAcard
        # =========================================
        def tamanho_responsivo():

            largura = page.width or 1200
            altura = page.height or 800

            # Define altura proporcional inteligente
            if largura < 600:
                altura_img = altura * 0.35

            elif largura < 1000:
                altura_img = altura * 0.50

            else:
                altura_img = altura * 0.75

            imagem.width = largura
            imagem.height = altura_img

        # =========================================
        # IMAGEM
        # =========================================
        imagem = ft.Image(
            src=imagens[index],
            fit=ft.BoxFit.CONTAIN,
            border_radius=15,
            gapless_playback=True,
        )

        indicadores = ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            spacing=8,
        )

        # =========================================
        # ATUALIZA IMAGEM
        # =========================================
        def atualizar_imagem():

            imagem.src = imagens[index]

            indicadores.controls.clear()

            for i in range(len(imagens)):

                ativo = i == index

                indicadores.controls.append(
                    ft.Container(
                        width=14 if ativo else 10,
                        height=14 if ativo else 10,
                        border_radius=20,
                        animate=200,
                        bgcolor=ft.Colors.BLUE if ativo else ft.Colors.GREY_400,
                        on_click=lambda e, i=i: selecionar(i),
                    )
                )

            page.update()

        # =========================================
        # NAVEGAÇÃO
        # =========================================
        def proxima(e=None):
            nonlocal index
            index = (index + 1) % len(imagens)
            atualizar_imagem()

        def anterior(e=None):
            nonlocal index
            index = (index - 1) % len(imagens)
            atualizar_imagem()

        def selecionar(i):
            nonlocal index
            index = i
            atualizar_imagem()

        # =========================================
        # AUTO PLAY
        # =========================================
        async def autoplay():

            while True:
                await asyncio.sleep(4)
                proxima()

        asyncio.create_task(autoplay())

        # =========================================
        # EVENTO RESIZE
        # =========================================
        def resize(e):
            tamanho_responsivo()
            page.update()

        page.on_resize = resize

        # Ajusta tamanho inicial
        tamanho_responsivo()

        # =========================================
        # STACK DO CARROSSEL
        # =========================================
        stack = ft.Container(
            content=ft.Stack(
                controls=[

                    imagem,

                    ft.Container(
                        content=ft.Row(
                            [
                                ft.IconButton(
                                    icon=ft.Icons.ARROW_BACK_IOS_NEW,
                                    on_click=anterior,
                                    icon_size=32,
                                    icon_color=self.config.cor['verde'],
                                ),

                                ft.IconButton(
                                    icon=ft.Icons.ARROW_FORWARD_IOS,
                                    on_click=proxima,
                                    icon_size=32,
                                    icon_color=self.config.cor['verde'],
                                ),
                            ],
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        ),
                        padding=10,
                        alignment=ft.Alignment.CENTER,
                    ),
                ]
            ),
            border_radius=20,
            clip_behavior=ft.ClipBehavior.HARD_EDGE,
            bgcolor=ft.Colors.BLACK_12,
        )

        atualizar_imagem()

        # =========================================
        # CONTAINER FINAL
        # =========================================
        return ft.Container(
            content=ft.Column(
                [
                    stack,
                    indicadores,
                ],
                spacing=15,
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
            ),
            expand=True,
            padding=10,
        )
        
    def icone_contato(self): 
        return ft.Row(
            alignment='center',
            controls=
            ft.Text(
                f'Emergências: {self.contato}',
                selectable=True, 
                weight=ft.FontWeight.BOLD, 
                size=22,
                color=self.config.cor['vermelho']
                ),
            )

    def banner(self):
        config = self.config

        return ft.Container(
            padding=10,
            shadow=ft.BoxShadow(
                blur_radius=20,
                color=ft.Colors.WHITE_12,
                offset=ft.Offset(0,2)),
            alignment=ft.Alignment.CENTER,
            content=ft.Column(
                [
                    ft.Text(config.texto['bannertxt1'], size=28, weight="bold", color=config.cor['vermelho']),
                    ft.Text(config.texto['bannertxt2'], size=16, weight='bold', color=config.cor['verde']),
                    ft.Button(ft.Text("🚑 Solicitar Ambulância", color='black', weight='bold',size=16), 
                        width=240,         
                        url=config.texto['whatsapp1']
                )
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                spacing=10,
                
            )
        )
    
    def servico_card(self, title: str, description: str, image_url: str, elemento):
        return ft.Container(
            content=ft.ResponsiveRow(
                controls=[
                    ft.Container(
                        col={"xs": 12, "md": 4},  # ocupa toda largura no celular, 1/3 no desktop
                        height=300,
                        clip_behavior=ft.ClipBehavior.HARD_EDGE,
                        content=ft.Image(
                            src=image_url,
                            fit=ft.BoxFit.COVER,
                            width=300,
                            height=150,
                        ),
                    ),
                    ft.Container(
                        col={"xs": 12, "md": 8},  # ocupa toda largura no celular, 2/3 no desktop
                        padding=10,
                        content=ft.Column(
                            controls=[
                                ft.Text(title, size=18, weight=ft.FontWeight.BOLD),
                                ft.Text(description),
                                elemento,
                            ]
                        ),
                    ),
                ]
            ),
            #border=ft.Border.all(1),
            border_radius=10,
            padding=5,
        )

    def servicos(self, page):
        config = self.config
        return ft.Column(
            controls=[
                self.servico_card(
                    "Remoções Hospitalares",
                    "Realizamos transportes intra-hospitalares, pacientes na residência, realização de exames, consulta e até mesmo transportes para outros estados. ",
                    "22.jpeg",
                    ft.Button(
                        "Solicitar Orçamento",
                        icon=ft.Icons.PHONE,
                        url=config.texto['whatsapp2'])
                ),
                self.servico_card(
                    "Ambulância para Eventos",
                    "Conte com a FMC para ter seu evento, festa, apresentação, esporte e muito mais com segurança.",
                    "10.jpeg",
                    ft.Button("Solicite por E-mail", icon=ft.Icons.MAIL, icon_color=config.cor['verde'],on_click=lambda e: page.go('/form1'))
                ),
                self.servico_card(
                    "Central de atendimento 24h",
                    "Estamos preparados para atender seu chamado via Whatsapp por toda a grande São Paulo",
                    "Central.gif",
                    ft.Row(controls=[
                        ft.Button("Whatsapp", ft.Image(
                            src="whatsapp.png", 
                            width=30, 
                            height=30),
                            url=config.texto['whatsapp1']),
                        ft.Text(f'Telefone: {self.contato}')

                    ])

                ),            
            ]
        )
