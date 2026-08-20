from datetime import timedelta

import flet as ft

from components.planning_event_card import planning_event_card


WEEKDAYS = [
    "Lundi",
    "Mardi",
    "Mercredi",
    "Jeudi",
    "Vendredi",
    "Samedi",
    "Dimanche",
]


def planning_calendar(monday, events, on_drop):
    day_columns = []

    for index, weekday in enumerate(WEEKDAYS):
        day = monday + timedelta(days=index)
        day_events = [event for event in events if event.day == day]
        controls = [planning_event_card(event) for event in day_events]

        if not controls:
            controls.append(
                ft.Container(
                    padding=20,
                    alignment=ft.Alignment.CENTER,
                    content=ft.Text("Aucune intervention", size=11, color=ft.Colors.BLACK_38),
                )
            )

        def accept(e, target_day=day):
            on_drop(e.src.data, target_day)

        day_columns.append(
            ft.DragTarget(
                group="planning",
                on_accept=accept,
                expand=True,
                content=ft.Container(
                expand=True,
                height=360,
                padding=10,
                border=ft.Border(right=ft.BorderSide(1, "#E8ECE9")),
                content=ft.Column(
                    spacing=10,
                    controls=[
                        ft.Column(
                            horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                            spacing=2,
                            controls=[
                                ft.Text(weekday, size=12, color=ft.Colors.BLACK_54),
                                ft.Text(str(day.day), size=20, weight=ft.FontWeight.BOLD),
                            ],
                        ),
                        ft.Divider(height=1, color="#E8ECE9"),
                        *controls,
                    ],
                ),
                ),
            )
        )

    return ft.Container(
        bgcolor=ft.Colors.WHITE,
        border=ft.Border.all(1, "#E1E7E3"),
        border_radius=14,
        clip_behavior=ft.ClipBehavior.ANTI_ALIAS,
        content=ft.Row(
            spacing=0,
            vertical_alignment=ft.CrossAxisAlignment.START,
            controls=day_columns,
        ),
    )
