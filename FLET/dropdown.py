
import flet as ft


def main(page: ft.Page):
    page.title = "Dropdown Example"

    text = ft.Text(value="")

    def dropdown_changed(e):
        text.value = f"Dropdown changed to {drop_down.value}"
        page.update()

    drop_down = ft.Dropdown(
        hint_text="Football Team",
        options=[
            ft.DropdownOption("Real Madrid"),
            ft.DropdownOption("Juventus"),
            ft.DropdownOption("Arsenal"),
        ],
        width=200,
        on_select=dropdown_changed,
    )

    page.add(drop_down, text)


if __name__ == "__main__":
    ft.run(main)
