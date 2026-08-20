from flet import (
    AppBar,
    Colors,
    Container,
    IconButton,
    Icons,
    MainAxisAlignment,
    Row,
)


def app_bar(handle_open_drawer, show_menu_button=True):
    return AppBar(
        bgcolor= Colors.WHITE,
        automatically_imply_leading=False,
        center_title=True,
        actions_padding=10,
        leading= IconButton(
            icon=Icons.MENU_SHARP,
            on_click=handle_open_drawer,
            icon_color= Colors.BLACK,
            visible=show_menu_button,
        ),
        actions=[
            IconButton(
                icon= Icons.NOTIFICATIONS_OUTLINED,
                icon_color= Colors.BLACK,
                ),
            IconButton(
                icon= Icons.PERSON_OUTLINED,
                icon_color= Colors.BLACK,
            )
                
        ]
    )


def desktop_header():
    return Container(
        height=64,
        padding=10,
        bgcolor=Colors.WHITE,
        content=Row(
            alignment=MainAxisAlignment.END,
            controls=[
                IconButton(
                    icon=Icons.NOTIFICATIONS_OUTLINED,
                    icon_color=Colors.BLACK,
                ),
                IconButton(
                    icon=Icons.PERSON_OUTLINED,
                    icon_color=Colors.BLACK,
                ),
            ],
        ),
    )
