from datetime import date, datetime

import flet as ft

from models.planning_event import PlanningEvent


def intervention_form(page, clients, on_saved):
    client_by_name = {client.name: client for client in clients}

    address = ft.TextField(
        label="Adresse",
        prefix_icon=ft.Icons.LOCATION_ON_OUTLINED,
    )

    def select_client(e):
        selected = client_by_name.get(e.control.value)
        if selected:
            address.value = selected.adress
            address.update()

    client = ft.Dropdown(
        label="Client",
        leading_icon=ft.Icons.PERSON_OUTLINE,
        options=[ft.DropdownOption(key=item.name, text=item.name) for item in clients],
        on_select=select_client,
    )
    title = ft.TextField(
        label="Prestation",
        prefix_icon=ft.Icons.DESIGN_SERVICES_OUTLINED,
        hint_text="Ex. Entretien du jardin",
    )
    intervention_date = ft.TextField(
        label="Date",
        prefix_icon=ft.Icons.CALENDAR_TODAY_OUTLINED,
        hint_text="JJ/MM/AAAA",
        value=date.today().strftime("%d/%m/%Y"),
    )
    start_time = ft.TextField(
        label="Heure de début",
        prefix_icon=ft.Icons.SCHEDULE,
        hint_text="09:00",
    )
    end_time = ft.TextField(
        label="Heure de fin",
        prefix_icon=ft.Icons.SCHEDULE,
        hint_text="11:00",
    )

    def close(e=None):
        page.pop_dialog()

    def save(e):
        text_fields = (title, address, intervention_date, start_time, end_time)
        client.error_text = None
        for field in text_fields:
            field.error = None

        if not client.value:
            client.error_text = "Sélectionnez un client"
        if not title.value.strip():
            title.error = "La prestation est obligatoire"
        if not address.value.strip():
            address.error = "L'adresse est obligatoire"

        try:
            parsed_date = datetime.strptime(intervention_date.value, "%d/%m/%Y").date()
        except ValueError:
            parsed_date = date.today()
            intervention_date.error = "Format attendu : JJ/MM/AAAA"

        try:
            parsed_start = datetime.strptime(start_time.value, "%H:%M").time()
        except ValueError:
            parsed_start = None
            start_time.error = "Format attendu : HH:MM"

        try:
            parsed_end = datetime.strptime(end_time.value, "%H:%M").time()
        except ValueError:
            parsed_end = None
            end_time.error = "Format attendu : HH:MM"

        if parsed_start and parsed_end and parsed_end <= parsed_start:
            end_time.error = "L'heure de fin doit être plus tardive"

        if client.error_text or any(field.error for field in text_fields):
            dialog.update()
            return

        on_saved(
            PlanningEvent(
                title=title.value.strip(),
                client=client.value,
                address=address.value.strip(),
                day=parsed_date,
                start_time=parsed_start,
                end_time=parsed_end,
            )
        )
        close()

    dialog = ft.AlertDialog(
        modal=True,
        scrollable=True,
        title=ft.Text("Nouvelle intervention", weight=ft.FontWeight.BOLD),
        content=ft.Container(
            width=480,
            content=ft.Column(
                tight=True,
                spacing=14,
                controls=[
                    client,
                    title,
                    address,
                    intervention_date,
                    ft.Row(
                        controls=[
                            ft.Container(expand=True, content=start_time),
                            ft.Container(expand=True, content=end_time),
                        ]
                    ),
                ],
            ),
        ),
        actions=[
            ft.TextButton(content="Annuler", on_click=close),
            ft.Button(
                content="Planifier",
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
        title.value = ""
        address.value = ""
        intervention_date.value = date.today().strftime("%d/%m/%Y")
        start_time.value = "09:00"
        end_time.value = "11:00"
        for field in (title, address, intervention_date, start_time, end_time):
            field.error = None
        page.show_dialog(dialog)

    return open_form
