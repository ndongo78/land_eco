from uuid import uuid4

import flet as ft

from models.client import Client


def client_form(page, on_saved):
    name = ft.TextField(label="Nom complet", prefix_icon=ft.Icons.PERSON_OUTLINE)
    phone = ft.TextField(label="Téléphone", prefix_icon=ft.Icons.PHONE_OUTLINED)
    address = ft.TextField(label="Adresse", prefix_icon=ft.Icons.LOCATION_ON_OUTLINED)

    def close_form(e=None):
        page.pop_dialog()

    def save_client(e):
        fields = (name, phone, address)
        for field in fields:
            field.error = None

        if not name.value.strip():
            name.error = "Le nom est obligatoire"
        if not phone.value.strip():
            phone.error = "Le téléphone est obligatoire"
        if not address.value.strip():
            address.error = "L'adresse est obligatoire"

        if any(field.error for field in fields):
            dialog.update()
            return

        on_saved(
            Client(
                id=uuid4(),
                name=name.value.strip(),
                phone=phone.value.strip(),
                adress=address.value.strip(),
            )
        )
        close_form()

    dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Ajouter un client", weight=ft.FontWeight.BOLD),
        content=ft.Container(
            width=440,
            content=ft.Column(
                tight=True,
                spacing=16,
                controls=[
                    ft.Text(
                        "Renseignez les coordonnées du nouveau client.",
                        color=ft.Colors.BLACK_54,
                    ),
                    name,
                    phone,
                    address,
                ],
            ),
        ),
        actions=[
            ft.TextButton(content="Annuler", on_click=close_form),
            ft.Button(
                content="Enregistrer",
                icon=ft.Icons.CHECK,
                bgcolor="#0B4228",
                color=ft.Colors.WHITE,
                on_click=save_client,
            ),
        ],
        actions_padding=20,
    )

    def open_form(e=None):
        for field in (name, phone, address):
            field.value = ""
            field.error = None
        page.show_dialog(dialog)

    return open_form
