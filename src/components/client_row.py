import flet as ft


def table_cell(control, expand: int):
    return ft.Container(expand=expand, content=control)


def client_row(client):
    initials = "".join(part[0] for part in client.name.split()[:2]).upper()

    return ft.Container(
        padding=ft.Padding(left=18, top=14, right=12, bottom=14),
        border=ft.Border(bottom=ft.BorderSide(1, "#EDF1EE")),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                table_cell(
                    ft.Row(
                        spacing=12,
                        controls=[
                            ft.CircleAvatar(
                                radius=20,
                                bgcolor="#DDF3E5",
                                color="#0B4228",
                                content=ft.Text(
                                    initials,
                                    weight=ft.FontWeight.BOLD,
                                ),
                            ),
                            ft.Column(
                                spacing=2,
                                controls=[
                                    ft.Text(
                                        client.name,
                                        color=ft.Colors.BLACK,
                                        weight=ft.FontWeight.W_600,
                                    ),
                                    ft.Text(
                                        f"Client #{str(client.id)[:6].upper()}",
                                        color=ft.Colors.BLACK_45,
                                        size=11,
                                    ),
                                ],
                            ),
                        ],
                    ),
                    3,
                ),
                table_cell(ft.Text(client.phone, color=ft.Colors.BLACK_87), 2),
                table_cell(
                    ft.Row(
                        spacing=6,
                        controls=[
                            ft.Icon(
                                ft.Icons.LOCATION_ON_OUTLINED,
                                size=17,
                                color="#5E7668",
                            ),
                            ft.Text(client.adress, color=ft.Colors.BLACK_87),
                        ],
                    ),
                    2,
                ),
                table_cell(
                    ft.Text(
                        client.created_at.strftime("%d/%m/%Y"),
                        color=ft.Colors.BLACK_54,
                    ),
                    2,
                ),
                ft.IconButton(
                    icon=ft.Icons.MORE_VERT,
                    icon_color=ft.Colors.BLACK_54,
                    tooltip="Actions",
                ),
            ],
        ),
    )
