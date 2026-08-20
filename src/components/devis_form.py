from datetime import date, timedelta
from uuid import uuid4

import flet as ft

from models.devis import Devis


def devis_form(page, clients, devis, on_saved):
    client = ft.Dropdown(
        label="Client",
        leading_icon=ft.Icons.PERSON_OUTLINE,
        options=[ft.DropdownOption(key=item.name, text=item.name) for item in clients],
    )
    amount = ft.TextField(
        label="Montant TTC",
        suffix="€",
        keyboard_type=ft.KeyboardType.NUMBER,
        prefix_icon=ft.Icons.EURO,
    )
    validity = ft.Dropdown(
        label="Durée de validité",
        value="30",
        leading_icon=ft.Icons.EVENT_OUTLINED,
        options=[
            ft.DropdownOption(key="15", text="15 jours"),
            ft.DropdownOption(key="30", text="30 jours"),
            ft.DropdownOption(key="60", text="60 jours"),
        ],
    )
    prestation_fields = []
    prestations = ft.Column(spacing=10)

    def add_prestation(e=None, value=""):
        field = ft.TextField(
            label=f"Prestation {len(prestation_fields) + 1}",
            value=value,
            prefix_icon=ft.Icons.DESIGN_SERVICES_OUTLINED,
            hint_text="Ex. Taille de haie, entretien du jardin...",
        )
        prestation_fields.append(field)
        prestations.controls.append(field)
        if e is not None:
            prestations.update()

    def close(e=None):
        page.pop_dialog()

    def save(e):
        client.error_text = None
        amount.error = None
        for field in prestation_fields:
            field.error = None

        if not client.value:
            client.error_text = "Sélectionnez un client"

        try:
            parsed_amount = float((amount.value or "").replace(" ", "").replace(",", "."))
            if parsed_amount <= 0:
                raise ValueError
        except ValueError:
            parsed_amount = 0
            amount.error = "Saisissez un montant valide"

        prestation_values = [
            field.value.strip() for field in prestation_fields if field.value.strip()
        ]
        if not prestation_values:
            prestation_fields[0].error = "Ajoutez au moins une prestation"

        if client.error_text or amount.error or not prestation_values:
            dialog.update()
            return

        today = date.today()
        on_saved(
            Devis(
                id=uuid4(),
                number=f"DEV-{today.year}-{len(devis) + 1:03d}",
                client_name=client.value,
                amount=parsed_amount,
                status="Brouillon",
                created_at=today,
                valid_until=today + timedelta(days=int(validity.value)),
                prestations=prestation_values,
            )
        )
        close()

    dialog = ft.AlertDialog(
        modal=True,
        title=ft.Text("Créer un devis", weight=ft.FontWeight.BOLD),
        content=ft.Container(
            width=440,
            content=ft.Column(
                tight=True,
                spacing=16,
                controls=[
                    ft.Text(
                        "Le devis sera enregistré avec le statut Brouillon.",
                        color=ft.Colors.BLACK_54,
                    ),
                    client,
                    ft.Text("Prestations", weight=ft.FontWeight.W_600),
                    prestations,
                    ft.TextButton(
                        content="Ajouter une ligne",
                        icon=ft.Icons.ADD,
                        on_click=add_prestation,
                    ),
                    amount,
                    validity,
                ],
            ),
        ),
        actions=[
            ft.TextButton(content="Annuler", on_click=close),
            ft.Button(
                content="Créer le devis",
                icon=ft.Icons.CHECK,
                bgcolor="#0B4228",
                color=ft.Colors.WHITE,
                on_click=save,
            ),
        ],
        actions_padding=20,
    )

    def open_form(e=None):
        client.value = None
        client.error_text = None
        amount.value = ""
        amount.error = None
        validity.value = "30"
        prestation_fields.clear()
        prestations.controls.clear()
        add_prestation()
        page.show_dialog(dialog)

    return open_form
