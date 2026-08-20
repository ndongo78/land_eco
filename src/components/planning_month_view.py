import calendar
from datetime import date

import flet as ft

from components.planning_event_card import planning_event_card


WEEKDAYS = ["Lun", "Mar", "Mer", "Jeu", "Ven", "Sam", "Dim"]


def planning_month_view(anchor, events, on_drop):
    weeks = calendar.Calendar(firstweekday=0).monthdatescalendar(
        anchor.year, anchor.month
    )

    def day_cell(day):
        day_events = [event for event in events if event.day == day]

        def accept(e):
            on_drop(e.src.data, day)

        return ft.DragTarget(
            group="planning",
            on_accept=accept,
            content=ft.Container(
                padding=7,
                bgcolor=ft.Colors.WHITE if day.month == anchor.month else "#F6F8F7",
                border=ft.Border.all(0.5, "#E1E7E3"),
                content=ft.Column(
                    spacing=5,
                    scroll=ft.ScrollMode.AUTO,
                    controls=[
                        ft.Text(
                            str(day.day),
                            size=12,
                            color=ft.Colors.BLACK if day.month == anchor.month else ft.Colors.BLACK_38,
                            weight=ft.FontWeight.W_600,
                        ),
                        *[
                            planning_event_card(event, compact=True)
                            for event in day_events
                        ],
                    ],
                ),
            ),
        )

    return ft.Column(
        spacing=0,
        horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
        controls=[
            ft.Row(
                spacing=0,
                controls=[
                    ft.Container(
                        expand=True,
                        padding=8,
                        alignment=ft.Alignment.CENTER,
                        content=ft.Text(day, size=12, color=ft.Colors.BLACK_54),
                    )
                    for day in WEEKDAYS
                ],
            ),
            ft.GridView(
                height=len(weeks) * 150,
                runs_count=7,
                spacing=0,
                run_spacing=0,
                child_aspect_ratio=1.2,
                scroll=ft.ScrollMode.HIDDEN,
                controls=[
                    day_cell(day)
                    for week in weeks
                    for day in week
                ],
            ),
        ],
    )
