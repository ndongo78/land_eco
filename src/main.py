
from flet import (
    Column,
    Container,
    CrossAxisAlignment,
    Page,
    Row,
    Text,
    run,
)

from database.config_db import connect_db
from database.migrations import client_schema
from database.seed import seed_clients
from screens.ui.side_bar import persistent_side_bar, side_bar
from screens.ui.app_bar import app_bar, desktop_header
from screens.client_screen import client_screen
from screens.devis_screen import devis_screen
from screens.home_screen import home_screen
from screens.planning_screen import planning_screen


def main(page: Page):
    desktop_breakpoint = 900
    large_screen = (page.width or 0) >= desktop_breakpoint

    page.padding = 0
    page.spacing = 0
    page.horizontal_alignment = CrossAxisAlignment.STRETCH

    async def handle_open_drawer(e):
        await page.show_drawer()

    page.appbar = app_bar(handle_open_drawer, show_menu_button=not large_screen)
    page.drawer = side_bar(page)
    
    db=connect_db()
    client_schema(db)
    seed_clients(db)

    def route_change(e=None):
        nonlocal large_screen
        page.controls.clear()

        print("ROUTE :", page.route)

        if page.route == "/":
            screen = home_screen(page, db)

        elif page.route == "/clients":
            screen = client_screen(page, db)
        
        elif page.route == "/planning":
            screen= planning_screen(page)    

        elif page.route == "/devis":
            screen = devis_screen(page)

        elif page.route == "/projets":
            screen = Text("Écran projets")

        elif page.route == "/agenda":
            screen = planning_screen(page)

        else:
            screen = Text("404 - Page introuvable")

        if large_screen:
            page.appbar = None
            main_content = Column(
                expand=True,
                spacing=0,
                controls=[
                    desktop_header(),
                    Container(expand=True, content=screen),
                ],
            )
        else:
            page.appbar = app_bar(handle_open_drawer, show_menu_button=True)
            main_content = Container(expand=True, content=screen)

        page.add(
            Row(
                expand=True,
                spacing=0,
                vertical_alignment=CrossAxisAlignment.STRETCH,
                controls=[
                    persistent_side_bar(page) if large_screen else Container(),
                    Container(expand=True, content=main_content),
                ],
            )
        )

        page.update()

    def handle_resize(e):
        nonlocal large_screen
        is_large = e.width >= desktop_breakpoint
        if is_large != large_screen:
            large_screen = is_large
            route_change()

    page.on_route_change = route_change
    page.on_resize = handle_resize

    # IMPORTANT : premier affichage
    route_change()


if __name__ == "__main__":
    run(main)
