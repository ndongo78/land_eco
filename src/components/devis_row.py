import flet as ft

from components.client_row import table_cell


STATUS_COLORS = {
    "Accepté": ("#E7F6EC", "#248044"),
    "Envoyé": ("#EAF3FF", "#2678C9"),
    "Brouillon": ("#F0F1F2", "#62686C"),
    "Expiré": ("#FDECEC", "#C43D3D"),
}


def devis_row(devis):
    status_bg, status_color = STATUS_COLORS.get(
        devis.status, ("#F0F1F2", "#62686C")
    )

    return ft.Container(
        padding=ft.Padding(left=18, top=14, right=12, bottom=14),
        border=ft.Border(bottom=ft.BorderSide(1, "#EDF1EE")),
        content=ft.Row(
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            controls=[
                table_cell(
                    ft.Text(
                        devis.number,
                        color="#0B4228",
                        weight=ft.FontWeight.W_600,
                    ),
                    2,
                ),
                table_cell(ft.Text(devis.client_name), 3),
                table_cell(
                    ft.Text(
                        f"{devis.amount:,.2f} €".replace(",", " "),
                        weight=ft.FontWeight.W_600,
                    ),
                    2,
                ),
                table_cell(
                    ft.Container(
                        padding=ft.Padding(left=10, top=5, right=10, bottom=5),
                        bgcolor=status_bg,
                        border_radius=20,
                        content=ft.Text(devis.status, size=12, color=status_color),
                    ),
                    2,
                ),
                table_cell(
                    ft.Text(
                        devis.valid_until.strftime("%d/%m/%Y"),
                        color=ft.Colors.BLACK_54,
                    ),
                    2,
                ),
                ft.IconButton(
                    icon=ft.Icons.MORE_VERT,
                    icon_color=ft.Colors.BLACK_54,
                    tooltip="Actions",
                ),
            ],
        ),
    )
