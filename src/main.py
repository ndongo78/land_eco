
from flet import (
    CrossAxisAlignment,
    Page,
    Text,
    run,
)

from screens.ui.side_bar import side_bar
from screens.ui.app_bar import app_bar
from screens.client_screen import client_screen
from screens.home_screen import home_screen


def main(page: Page):
    page.padding = 0
    page.spacing = 0
    page.horizontal_alignment = CrossAxisAlignment.STRETCH

    async def handle_open_drawer(e):
        await page.show_drawer()

    page.appbar = app_bar(handle_open_drawer)
    page.drawer = side_bar(page)

    def route_change(e=None):
        page.controls.clear()

        print("ROUTE :", page.route)

        if page.route == "/":
            page.add(
                home_screen(page)
            )

        elif page.route == "/clients":
            page.add(
                client_screen(
                    page,
                )
            )

        elif page.route == "/devis":
            page.add(
                Text("Écran devis")
            )

        elif page.route == "/projets":
            page.add(
                Text("Écran projets")
            )

        else:
            page.add(
                Text("404 - Page introuvable")
            )

        page.update()

    page.on_route_change = route_change

    # IMPORTANT : premier affichage
    route_change()


if __name__ == "__main__":
    run(main)
