import flet as ft

from components.client_form import client_form
from components.client_summary_card import client_summary_card
from components.client_table import client_table
from database.services.client_service import ClientService


def client_screen(page: ft.Page, db):
    client_service = ClientService(db)
    clients = client_service.list_client()
    total_value = ft.Text(
        str(len(clients)), size=23, color=ft.Colors.BLACK,
        weight=ft.FontWeight.BOLD,
    )
    active_value = ft.Text(
        str(len(clients)), size=23, color=ft.Colors.BLACK,
        weight=ft.FontWeight.BOLD,
    )
    table, refresh_table = client_table(clients)

    def add_client(client):
        client_service.create_client(client)
        clients.append(client)
        total_value.value = str(len(clients))
        active_value.value = str(len(clients))
        total_value.update()
        active_value.update()
        refresh_table()

    open_client_form = client_form(page, add_client)

    return ft.Container(
        expand=True,
        bgcolor="#F7F9F8",
        padding=ft.Padding(left=28, top=24, right=28, bottom=28),
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=22,
            controls=[
                page_header(open_client_form),
                ft.Row(
                    spacing=16,
                    wrap=True,
                    controls=[
                        client_summary_card(
                            "Total clients", total_value,
                            ft.Icons.PEOPLE_OUTLINE, "#EAF7EE", "#26834A",
                        ),
                        client_summary_card(
                            "Nouveaux ce mois", "+3",
                            ft.Icons.PERSON_ADD_OUTLINED, "#EDF5FF", "#2688D9",
                        ),
                        client_summary_card(
                            "Clients actifs", active_value,
                            ft.Icons.VERIFIED_OUTLINED, "#FFF7E6", "#C78100",
                        ),
                    ],
                ),
                table,
            ],
        ),
    )


def page_header(open_client_form):
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                spacing=4,
                controls=[
                    ft.Text(
                        "Clients",
                        size=30,
                        color=ft.Colors.BLACK,
                        weight=ft.FontWeight.BOLD,
                    ),
                    ft.Text(
                        "Gérez vos clients et leurs coordonnées.",
                        color=ft.Colors.BLACK_54,
                    ),
                ],
            ),
            ft.Button(
                content="Ajouter un client",
                icon=ft.Icons.ADD,
                bgcolor="#0B4228",
                color=ft.Colors.WHITE,
                height=46,
                on_click=open_client_form,
            ),
        ],
    )
