import flet as ft

from components.client_summary_card import client_summary_card
from components.devis_form import devis_form
from components.devis_table import devis_table
from client_data import clients
from devis_data import devis


def devis_screen(page: ft.Page):
    accepted_total = sum(item.amount for item in devis if item.status == "Accepté")
    total_value = ft.Text(
        str(len(devis)), size=23, weight=ft.FontWeight.BOLD,
    )
    table, refresh_table = devis_table(devis)

    def add_devis(item):
        devis.append(item)
        total_value.value = str(len(devis))
        total_value.update()
        refresh_table()

    open_devis_form = devis_form(page, clients, devis, add_devis)

    return ft.Container(
        expand=True,
        bgcolor="#F7F9F8",
        padding=ft.Padding(left=28, top=24, right=28, bottom=28),
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=22,
            controls=[
                page_header(open_devis_form),
                ft.Row(
                    spacing=16,
                    wrap=True,
                    controls=[
                        client_summary_card(
                            "Total devis", total_value,
                            ft.Icons.DESCRIPTION_OUTLINED, "#EDF5FF", "#2678C9",
                        ),
                        client_summary_card(
                            "En attente",
                            str(sum(item.status == "Envoyé" for item in devis)),
                            ft.Icons.SCHEDULE, "#FFF7E6", "#C78100",
                        ),
                        client_summary_card(
                            "Montant accepté", f"{accepted_total:,.0f} €".replace(",", " "),
                            ft.Icons.CHECK_CIRCLE_OUTLINE, "#EAF7EE", "#26834A",
                        ),
                    ],
                ),
                table,
            ],
        ),
    )


def page_header(open_devis_form):
    return ft.Row(
        alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
        vertical_alignment=ft.CrossAxisAlignment.CENTER,
        controls=[
            ft.Column(
                spacing=4,
                controls=[
                    ft.Text("Devis", size=30, weight=ft.FontWeight.BOLD),
                    ft.Text(
                        "Créez, envoyez et suivez vos propositions commerciales.",
                        color=ft.Colors.BLACK_54,
                    ),
                ],
            ),
            ft.Button(
                content="Nouveau devis",
                icon=ft.Icons.ADD,
                bgcolor="#0B4228",
                color=ft.Colors.WHITE,
                height=46,
                on_click=open_devis_form,
            ),
        ],
    )
