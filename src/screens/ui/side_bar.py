import flet as ft


def side_bar(page: ft.Page):

    async def handle_change(e):
        index = e.control.selected_index

        routes = [
            "/",
            "/clients",
            "/devis",
            "/projets",
            "/interventions",
            "/factures",
            "/services",
            "/agenda",
            "/settings",
        ]

        await page.close_drawer()
        await page.push_route(routes[index])

    return ft.NavigationDrawer(
        width=290,
        bgcolor="#0B4228",
        selected_index=0,
        indicator_color="#2F6E4B",
        on_change=handle_change,

        controls=[
            # Header
            ft.Container(
                padding=ft.Padding(left=22, top=30, right=20, bottom=25),
                content=ft.Row(
                    controls=[
                        ft.Icon(
                            ft.Icons.ECO_OUTLINED,
                            color=ft.Colors.WHITE,
                            size=32,
                        ),
                        ft.Text(
                            "LANDSCAP",
                            color=ft.Colors.WHITE,
                            size=22,
                            weight=ft.FontWeight.BOLD,
                        ),
                    ],
                ),
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.HOME_OUTLINED,
                selected_icon=ft.Icons.HOME,
                label="Accueil",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.PEOPLE_OUTLINE,
                selected_icon=ft.Icons.PEOPLE,
                label="Clients",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.DESCRIPTION_OUTLINED,
                selected_icon=ft.Icons.DESCRIPTION,
                label="Devis",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.WORK_OUTLINE,
                selected_icon=ft.Icons.WORK,
                label="Projets",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.CALENDAR_MONTH_OUTLINED,
                selected_icon=ft.Icons.CALENDAR_MONTH,
                label="Interventions",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.RECEIPT_LONG_OUTLINED,
                selected_icon=ft.Icons.RECEIPT_LONG,
                label="Factures",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.INVENTORY_2_OUTLINED,
                selected_icon=ft.Icons.INVENTORY_2,
                label="Produits & Services",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.EVENT_OUTLINED,
                selected_icon=ft.Icons.EVENT,
                label="Agenda",
            ),

            ft.NavigationDrawerDestination(
                icon=ft.Icons.SETTINGS_OUTLINED,
                selected_icon=ft.Icons.SETTINGS,
                label="Paramètres",
            ),

            ft.Divider(
                color="#39664D",
                height=30,
            ),

            # Profil
            ft.Container(
                padding=20,
                content=ft.Row(
                    controls=[
                        ft.CircleAvatar(
                            content=ft.Text("DN"),
                            bgcolor="#A5D6A7",
                        ),

                        ft.Column(
                            spacing=2,
                            controls=[
                                ft.Text(
                                    "Dahirou Ndongo",
                                    color=ft.Colors.WHITE,
                                    weight=ft.FontWeight.BOLD,
                                ),
                                ft.Text(
                                    "Paysagiste",
                                    color=ft.Colors.WHITE70,
                                    size=12,
                                ),
                            ],
                        ),

                        ft.Icon(
                            ft.Icons.KEYBOARD_ARROW_DOWN,
                            color=ft.Colors.WHITE,
                        ),
                    ],
                ),
            ),
        ],
    )
