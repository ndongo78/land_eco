from flet import CrossAxisAlignment, Page, run

from screens.dasbord_screen import dasbord_screen
from screens.ui.side_bar import side_bar
from screens.ui.app_bar import app_bar


def main(page: Page):
    page.padding = 0
    page.spacing = 0
    page.horizontal_alignment = CrossAxisAlignment.STRETCH
    
    async def handle_open_drawer():
        await page.show_drawer()
    
    page.appbar =app_bar(handle_open_drawer)
    page.drawer = side_bar(page)
    page.add(
        dasbord_screen()
    )


if __name__ == "__main__":
    run(main)
