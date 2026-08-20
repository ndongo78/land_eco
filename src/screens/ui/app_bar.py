from flet import (
    AppBar,
    Colors,
    IconButton,
    Icons,
)


def app_bar(handle_open_drawer):
    return AppBar(
        bgcolor= Colors.WHITE,
        center_title=True,
        actions_padding=10,
        leading= IconButton(
            icon=Icons.MENU_SHARP,
            on_click=handle_open_drawer,
            icon_color= Colors.BLACK,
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