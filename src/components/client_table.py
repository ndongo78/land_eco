import flet as ft

from components.client_row import client_row, table_cell


def client_table(clients):
    rows = ft.Column(spacing=0)
    result_count = ft.Text(color=ft.Colors.BLACK_54, size=13)

    def render(query=""):
        query = query.strip().lower()
        results = [
            client
            for client in clients
            if query in client.name.lower()
            or query in client.phone.lower()
            or query in client.adress.lower()
        ]
        rows.controls = [client_row(client) for client in results]
        if not results:
            rows.controls = [
                ft.Container(
                    padding=40,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Column(
                        tight=True,
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        controls=[
                            ft.Icon(
                                ft.Icons.PERSON_SEARCH_OUTLINED,
                                size=38,
                                color=ft.Colors.BLACK_26,
                            ),
                            ft.Text("Aucun client trouvé", color=ft.Colors.BLACK_45),
                        ],
                    ),
                )
            ]
        result_count.value = f"{len(results)} client(s)"

    def search(e):
        render(e.control.value)
        rows.update()
        result_count.update()

    render()

    header = ft.Container(
        padding=ft.Padding(left=18, top=12, right=12, bottom=12),
        bgcolor="#F6F8F7",
        border=ft.Border(bottom=ft.BorderSide(1, "#E1E7E3")),
        content=ft.Row(
            controls=[
                table_cell(ft.Text("CLIENT", size=12, color=ft.Colors.BLACK_54), 3),
                table_cell(ft.Text("TÉLÉPHONE", size=12, color=ft.Colors.BLACK_54), 2),
                table_cell(ft.Text("ADRESSE", size=12, color=ft.Colors.BLACK_54), 2),
                table_cell(ft.Text("AJOUTÉ LE", size=12, color=ft.Colors.BLACK_54), 2),
                ft.Container(width=48),
            ],
        ),
    )

    table = ft.Container(
        bgcolor=ft.Colors.WHITE,
        border=ft.Border.all(1, "#E1E7E3"),
        border_radius=14,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Column(
            spacing=0,
            controls=[
                ft.Container(
                    padding=16,
                    content=ft.Row(
                        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                        controls=[
                            ft.TextField(
                                width=360,
                                height=46,
                                hint_text="Rechercher un client...",
                                prefix_icon=ft.Icons.SEARCH,
                                border_color="#D6DED9",
                                focused_border_color="#2F6E4B",
                                border_radius=10,
                                on_change=search,
                            ),
                            result_count,
                        ],
                    ),
                ),
                header,
                rows,
            ],
        ),
    )

    def refresh():
        render()
        rows.update()
        result_count.update()

    return table, refresh
