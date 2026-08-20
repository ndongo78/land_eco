import flet as ft


def client_summary_card(title, value, icon, bgcolor, icon_color):
    value_control = value if isinstance(value, ft.Control) else ft.Text(
        value,
        size=23,
        color=ft.Colors.BLACK,
        weight=ft.FontWeight.BOLD,
    )

    return ft.Container(
        width=240,
        padding=18,
        bgcolor=ft.Colors.WHITE,
        border=ft.Border.all(1, "#E1E7E3"),
        border_radius=14,
        content=ft.Row(
            spacing=14,
            controls=[
                ft.Container(
                    width=46,
                    height=46,
                    bgcolor=bgcolor,
                    border_radius=12,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Icon(icon, color=icon_color, size=24),
                ),
                ft.Column(
                    spacing=2,
                    controls=[
                        ft.Text(title, size=13, color=ft.Colors.BLACK_54),
                        value_control,
                    ],
                ),
            ],
        ),
    )
