import flet as ft


STATUS_COLORS = {
    "Planifiée": ("#EAF3FF", "#2678C9"),
    "En cours": ("#FFF4D9", "#B57400"),
    "Terminée": ("#E7F6EC", "#248044"),
}


def planning_event_card(event, compact=False):
    bgcolor, color = STATUS_COLORS.get(event.status, ("#F0F1F2", "#62686C"))
    start = event.start_time.strftime("%H:%M")
    end = event.end_time.strftime("%H:%M")

    card = ft.Container(
        padding=12,
        bgcolor=bgcolor,
        border=ft.Border(left=ft.BorderSide(4, color)),
        border_radius=10,
        content=ft.Column(
            spacing=6,
            controls=[
                ft.Text(f"{start} – {end}", size=11, color=color),
                ft.Text(event.title, weight=ft.FontWeight.W_600, max_lines=2),
                ft.Row(
                    visible=not compact,
                    spacing=5,
                    controls=[
                        ft.Icon(ft.Icons.PERSON_OUTLINE, size=14, color=ft.Colors.BLACK_54),
                        ft.Text(event.client, size=12, color=ft.Colors.BLACK_54),
                    ],
                ),
                ft.Row(
                    visible=not compact,
                    spacing=5,
                    controls=[
                        ft.Icon(ft.Icons.LOCATION_ON_OUTLINED, size=14, color=ft.Colors.BLACK_54),
                        ft.Text(event.address, size=11, color=ft.Colors.BLACK_54),
                    ],
                ),
            ],
        ),
    )

    return ft.Draggable(
        group="planning",
        data=event,
        content=card,
        content_when_dragging=ft.Container(height=card.height, opacity=0.35),
        content_feedback=ft.Container(width=220, content=card),
    )
