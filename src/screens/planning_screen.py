from datetime import date, timedelta

import flet as ft

from components.client_summary_card import client_summary_card
from components.intervention_form import intervention_form
from components.planning_calendar import planning_calendar
from components.planning_day_view import planning_day_view
from components.planning_month_view import planning_month_view
from planning_data import planning_events
from client_data import clients


MONTHS = [
    "janvier", "février", "mars", "avril", "mai", "juin",
    "juillet", "août", "septembre", "octobre", "novembre", "décembre",
]


def planning_screen(page: ft.Page):
    state = {"view": "week", "date": date.today()}
    period = ft.Text(color=ft.Colors.BLACK_54)
    calendar_host = ft.Container(expand=True)
    intervention_count = ft.Text(
        str(len(planning_events)), size=23, weight=ft.FontWeight.BOLD,
    )
    hours_count = ft.Text(size=23, weight=ft.FontWeight.BOLD)

    def monday_of(day):
        return day - timedelta(days=day.weekday())

    def shift_month(day, offset):
        month_index = day.month - 1 + offset
        year = day.year + month_index // 12
        month = month_index % 12 + 1
        return date(year, month, 1)

    def period_label():
        current = state["date"]
        if state["view"] == "day":
            return f"{current.day} {MONTHS[current.month - 1]} {current.year}"
        if state["view"] == "month":
            return f"{MONTHS[current.month - 1].capitalize()} {current.year}"
        monday = monday_of(current)
        sunday = monday + timedelta(days=6)
        return f"{monday.day} {MONTHS[monday.month - 1]} – {sunday.day} {MONTHS[sunday.month - 1]} {sunday.year}"

    def move_event(event, target_day):
        event.day = target_day
        render_calendar()

    def total_hours():
        return sum(
            (event.end_time.hour + event.end_time.minute / 60)
            - (event.start_time.hour + event.start_time.minute / 60)
            for event in planning_events
        )

    def add_intervention(event):
        planning_events.append(event)
        state["date"] = event.day
        intervention_count.value = str(len(planning_events))
        hours_count.value = f"{total_hours():g} h"
        intervention_count.update()
        hours_count.update()
        render_calendar()

    def build_calendar():
        current = state["date"]
        if state["view"] == "day":
            return planning_day_view(current, planning_events, move_event)
        if state["view"] == "month":
            return planning_month_view(current, planning_events, move_event)
        return planning_calendar(monday_of(current), planning_events, move_event)

    def render_calendar():
        period.value = period_label()
        calendar_host.content = build_calendar()
        period.update()
        calendar_host.update()

    def change_view(e):
        state["view"] = e.control.selected[0]
        render_calendar()

    def navigate(offset):
        if state["view"] == "month":
            state["date"] = shift_month(state["date"], offset)
        elif state["view"] == "week":
            state["date"] += timedelta(days=7 * offset)
        else:
            state["date"] += timedelta(days=offset)
        render_calendar()

    def go_today(e):
        state["date"] = date.today()
        render_calendar()

    hours_count.value = f"{total_hours():g} h"
    open_intervention_form = intervention_form(page, clients, add_intervention)

    view_selector = ft.SegmentedButton(
        selected=["week"],
        show_selected_icon=False,
        on_change=change_view,
        segments=[
            ft.Segment(value="day", label="Jour"),
            ft.Segment(value="week", label="Semaine"),
            ft.Segment(value="month", label="Mois"),
        ],
    )

    calendar_host.content = build_calendar()
    period.value = period_label()

    return ft.Container(
        expand=True,
        bgcolor="#F7F9F8",
        padding=ft.Padding(left=28, top=24, right=28, bottom=28),
        content=ft.Column(
            expand=True,
            scroll=ft.ScrollMode.AUTO,
            spacing=22,
            horizontal_alignment=ft.CrossAxisAlignment.STRETCH,
            controls=[
                ft.Column(
                    spacing=14,
                    controls=[
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                ft.Column(
                                    spacing=4,
                                    controls=[
                                        ft.Text(
                                            "Planning",
                                            size=30,
                                            weight=ft.FontWeight.BOLD,
                                        ),
                                        period,
                                    ],
                                ),
                                ft.Button(
                                    content="Nouvelle intervention",
                                    icon=ft.Icons.ADD,
                                    bgcolor="#0B4228",
                                    color=ft.Colors.WHITE,
                                    on_click=open_intervention_form,
                                ),
                            ],
                        ),
                        ft.Row(
                            alignment=ft.MainAxisAlignment.SPACE_BETWEEN,
                            controls=[
                                view_selector,
                                ft.Row(
                                    spacing=4,
                                    controls=[
                                        ft.IconButton(
                                            ft.Icons.CHEVRON_LEFT,
                                            tooltip="Période précédente",
                                            on_click=lambda e: navigate(-1),
                                        ),
                                        ft.OutlinedButton(
                                            content="Aujourd'hui",
                                            on_click=go_today,
                                        ),
                                        ft.IconButton(
                                            ft.Icons.CHEVRON_RIGHT,
                                            tooltip="Période suivante",
                                            on_click=lambda e: navigate(1),
                                        ),
                                    ],
                                ),
                            ],
                        ),
                    ],
                ),
                ft.Row(
                    spacing=16,
                    wrap=True,
                    controls=[
                        client_summary_card(
                            "Interventions", intervention_count,
                            ft.Icons.CALENDAR_MONTH_OUTLINED, "#EDF5FF", "#2678C9",
                        ),
                        client_summary_card(
                            "Heures planifiées", hours_count,
                            ft.Icons.SCHEDULE, "#FFF7E6", "#C78100",
                        ),
                        client_summary_card(
                            "Terminées",
                            str(sum(event.status == "Terminée" for event in planning_events)),
                            ft.Icons.CHECK_CIRCLE_OUTLINE, "#EAF7EE", "#26834A",
                        ),
                    ],
                ),
                calendar_host,
            ],
        ),
    )
