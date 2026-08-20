from flet import (
    Container,
    Column,
    Text,
    Icon,
    Colors,
    FontWeight,
    CrossAxisAlignment,
)


def stat_card(
    title: str,
    value: str,
    subtitle: str,
    icon,
    bgcolor,
    icon_bgcolor,
    subtitle_color,
):
    return Container(
        width=200,
        height=190,
        padding=20,
        bgcolor=bgcolor,
        border_radius=16,
        

        content=Column(
            spacing=10,
            horizontal_alignment=CrossAxisAlignment.START,
            controls=[
                Container(
                    width=48,
                    height=48,
                    bgcolor=icon_bgcolor,
                    border_radius=24,
                    content=Icon(
                        icon,
                        size=25,
                        color=Colors.BLACK,
                    ),
                ),

                Text(
                    value,
                    size=28,
                    weight=FontWeight.BOLD,
                    color=Colors.BLACK,
                ),

                Text(
                    title,
                    size=16,
                    color=Colors.BLACK,
                ),

                Text(
                    subtitle,
                    size=14,
                    color=subtitle_color,
                    weight=FontWeight.BOLD,
                ),
            ],
        ),
    )