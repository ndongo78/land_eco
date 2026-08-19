from flet import (
    AppBar,
    Colors,
    IconButton,
    Icons,
)


def app_bar(handle_open_drawer):
    return AppBar(
        center_title=True,
        actions_padding=10,
        leading= IconButton(
            icon=Icons.MENU_SHARP,
            on_click=handle_open_drawer
        ),
        actions=[
            IconButton(
                icon= Icons.NOTIFICATIONS_OUTLINED,
                ),
            IconButton(
                icon= Icons.PERSON_OUTLINED,
            )
                
        ]
    )