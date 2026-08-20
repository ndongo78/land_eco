import flet as ft

from components.client_row import table_cell
from components.devis_row import devis_row


def devis_table(items):
    rows = ft.Column(spacing=0)
    result_count = ft.Text(color=ft.Colors.BLACK_54, size=13)

    def render(query=""):
        query = query.strip().lower()
        results = [
            item for item in items
            if query in item.number.lower()
            or query in item.client_name.lower()
            or query in item.status.lower()
        ]
        rows.controls = [devis_row(item) for item in results]
        result_count.value = f"{len(results)} devis"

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
                table_cell(ft.Text("NUMÉRO", size=12, color=ft.Colors.BLACK_54), 2),
                table_cell(ft.Text("CLIENT", size=12, color=ft.Colors.BLACK_54), 3),
                table_cell(ft.Text("MONTANT", size=12, color=ft.Colors.BLACK_54), 2),
                table_cell(ft.Text("STATUT", size=12, color=ft.Colors.BLACK_54), 2),
                table_cell(ft.Text("VALIDITÉ", size=12, color=ft.Colors.BLACK_54), 2),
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
                                hint_text="Rechercher un devis...",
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
