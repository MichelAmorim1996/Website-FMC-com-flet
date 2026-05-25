import flet as ft
from components import configuracoes, views

def sobre(page):
    config = configuracoes.Inicial()
    layout = views.Views()

    # Banner com imagem
    image1 = ft.Image(
        src="icon.png",
        fit=ft.BoxFit.COVER,
        height=80
    )

    # Função auxiliar para criar cards
    def criar_card(titulo, texto, icone, cor, gradiente):
        return ft.Card(
            elevation=6,
            content=ft.Container(
                gradient=ft.LinearGradient(
                    begin=ft.Alignment(-1, -1),
                    end=ft.Alignment(1, 1),
                    colors=gradiente
                ),
                border_radius=12,
                padding=20,
                content=ft.Column(
                    [
                        ft.Icon(icone, size=50, color=cor),
                        ft.Text(titulo, weight=ft.FontWeight.BOLD, size=18, color=cor),
                        ft.Text(texto, size=18, text_align=ft.TextAlign.CENTER),
                    ],
                    alignment="center",
                    horizontal_alignment="center"
                )
            )
        )

    # Função auxiliar para linhas de valores
    def linha(titulo, texto):
        return ft.ResponsiveRow(
            controls=[
                ft.Text(titulo, weight="bold", size=18, text_align="center"),
                ft.Text(texto, size=18, text_align="center"),
            ]
        )

    # Texto de apresentação
    sobre_texto = ft.Card(
        elevation=6,
        content=ft.Container(
            gradient=ft.LinearGradient(
                begin=ft.Alignment(-1, -1),
                end=ft.Alignment(1, 1),
                colors=["#bff0e4", "#b8b8b8"]
            ),
            padding=20,
            content=ft.Column([
                ft.Row([image1],alignment='center'),
                ft.Text(
                "Somos uma empresa especializada em remoções médicas e "
                "apoio a eventos, oferecendo atendimento rápido, seguro e "
                "profissional. Nossa equipe é formada por profissionais "
                "treinados e comprometidos com o bem-estar dos pacientes.",
                size=18,
                
                text_align=ft.TextAlign.LEFT,
            )])
            
            
            
            
        )
    )

    # Cards de serviços
    servicos = ft.ResponsiveRow(
        controls=[
            sobre_texto,
            criar_card(
                "Missão",
                "Prestar atendimento pré-hospitalar e transporte de pacientes "
                "com excelência, agilidade e humanização, preservando vidas e "
                "oferecendo segurança máxima em cada quilômetro percorrido.",
                ft.Icons.HEALTH_AND_SAFETY,
                "red",
                ["#ffcccc", "#ffe5e5"]
            ),
            criar_card(
                "Visão",
                "Ser a principal referência em soluções de saúde móvel e suporte "
                "a urgências em São Paulo, reconhecida pela modernidade de nossa "
                "frota e pela qualificação técnica insuperável de nossa equipe.",
                ft.Icons.PUBLIC,
                "blue",
                ["#cce0ff", "#e5f0ff"]
            ),
            ft.Card(
                elevation=6,
                content=ft.Container(
                    gradient=ft.LinearGradient(
                        begin=ft.Alignment(-1, -1),
                        end=ft.Alignment(1, 1),
                        colors=["#ccffcc", "#e5ffe5"]
                    ),
                    border_radius=12,
                    padding=20,
                    content=ft.Column(
                        [
                            ft.Icon(ft.Icons.VOLUNTEER_ACTIVISM, size=50, color="green"),
                            ft.Text("Valores", weight=ft.FontWeight.BOLD, size=18, color="green"),
                            linha("Vida em Primeiro Lugar:", "Nosso compromisso absoluto é com a preservação e o bem-estar do paciente."),
                            linha("Agilidade com Segurança:", "Atuamos com rapidez, mas nunca comprometemos os protocolos de segurança viária e médica."),
                            linha("Humanização:", "Tratamos cada paciente e familiar com respeito, paciência e acolhimento."),
                            linha("Ética e Transparência:", "Operamos com integridade perante pacientes, hospitais e parceiros."),
                            linha("Melhoria Contínua:", "Investimos constantemente em treinamentos e tecnologia de ponta para salvar mais vidas."),
                        ],
                        alignment="center",
                        horizontal_alignment="center"
                    )
                )
            ),
        ]
    )

    return ft.Column(
        controls=[
            layout.header(page),
            ft.Divider(),
            ft.Row([ft.Text("A FMC e seus cuidados:", weight='bold', size=30, color=config.cor['verde']),],alignment='center'),
            

            servicos,
            layout.footer(page)
        ],
        scroll="auto",
        expand=True
    )
