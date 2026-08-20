

from flet import Border, Colors, Container, Icon, IconData, Row, Text


def btn_menu(
    on_tap,
    title: str,
    icon: IconData,
    icon_color: str
):
    return Container(
        width=200,
        height=56,
        padding=12,
        bgcolor=Colors.WHITE,
        border=Border.all(0.5, Colors.BLACK_26),
        border_radius=10,
        on_click=on_tap,
        content=Row(
            spacing=10,
            controls=[
                Icon(icon, color=icon_color),
                Text(title, color=Colors.BLACK),
            ],
        ),
    )
