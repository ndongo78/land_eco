import flet as ft


ROUTES = [
    ("/", "Accueil", ft.Icons.HOME_OUTLINED),
    ("/clients", "Clients", ft.Icons.PEOPLE_OUTLINE),
    ("/planning", "Planning", ft.Icons.CALENDAR_MONTH_OUTLINED),
    ("/devis", "Devis", ft.Icons.DESCRIPTION_OUTLINED),
    ("/projets", "Projets", ft.Icons.WORK_OUTLINE),
    ("/factures", "Factures", ft.Icons.RECEIPT_LONG_OUTLINED),
    ("/services", "Produits & Services", ft.Icons.INVENTORY_2_OUTLINED),
    ("/agenda", "Agenda", ft.Icons.EVENT_OUTLINED),
    ("/settings", "Paramètres", ft.Icons.SETTINGS_OUTLINED),
]


def side_bar(page: ft.Page):

    async def handle_change(e):
        index = e.control.selected_index

        await page.close_drawer()
        await page.push_route(ROUTES[index][0])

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
                                    color=ft.Colors.WHITE_70,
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


def persistent_side_bar(page: ft.Page):
    """Sidebar toujours visible sur les écrans larges."""

    async def navigate(e):
        await page.push_route(e.control.data)

    menu_items = []
    for route, label, icon in ROUTES:
        selected = page.route == route
        menu_items.append(
            ft.Container(
                margin=ft.Margin(left=10, right=10),
                border_radius=10,
                clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
                content=ft.ListTile(
                    data=route,
                    leading=ft.Icon(icon, color=ft.Colors.WHITE),
                    title=ft.Text(label, color=ft.Colors.WHITE),
                    selected=selected,
                    selected_tile_color="#2F6E4B",
                    hover_color="#245C40",
                    on_click=navigate,
                ),
            )
        )

    return ft.Container(
        width=290,
        bgcolor="#0B4228",
        padding=ft.Padding(top=20, bottom=20),
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            controls=[
                ft.Container(
                    padding=ft.Padding(left=22, top=10, right=20, bottom=20),
                    content=ft.Row(
                        controls=[
                            ft.Icon(ft.Icons.ECO_OUTLINED, color=ft.Colors.WHITE, size=32),
                            ft.Text(
                                "LANDSCAP",
                                color=ft.Colors.WHITE,
                                size=22,
                                weight=ft.FontWeight.BOLD,
                            ),
                        ]
                    ),
                ),
                *menu_items,
                ft.Divider(color="#39664D", height=20),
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
                                expand=True,
                                controls=[
                                    ft.Text(
                                        "Dahirou Ndongo",
                                        color=ft.Colors.WHITE,
                                        weight=ft.FontWeight.BOLD,
                                    ),
                                    ft.Text(
                                        "Paysagiste",
                                        color=ft.Colors.WHITE_70,
                                        size=12,
                                    ),
                                ],
                            ),
                            ft.Icon(
                                ft.Icons.KEYBOARD_ARROW_DOWN,
                                color=ft.Colors.WHITE,
                            ),
                        ]
                    ),
                ),
            ],
        ),
    )
