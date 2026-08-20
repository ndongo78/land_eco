import flet as ft

from components.planning_event_card import planning_event_card


def planning_day_view(day, events, on_drop):
    day_events = [event for event in events if event.day == day]
    controls = [planning_event_card(event) for event in day_events]

    if not controls:
        controls.append(
            ft.Container(
                height=180,
                alignment=ft.Alignment.CENTER,
                content=ft.Text(
                    "Aucune intervention ce jour",
                    color=ft.Colors.BLACK_38,
                ),
            )
        )

    def accept(e):
        on_drop(e.src.data, day)

    return ft.DragTarget(
        group="planning",
        on_accept=accept,
        content=ft.Container(
            padding=18,
            bgcolor=ft.Colors.WHITE,
            border=ft.Border.all(1, "#E1E7E3"),
            border_radius=14,
            content=ft.Column(spacing=12, controls=controls),
        ),
    )
