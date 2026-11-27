
import flet as ft


def main(page: ft.Page):
    page.title = "Radio Button Example"

    text = ft.Text(value="")

    def radiogroup_changed(e):
        selected = e.control.value or e.data
        text.value = f"Your favourite football team is {selected}"
        page.update()

    radio_group = ft.RadioGroup(
        content=ft.Column(
            controls=[
                ft.Radio(
                    value="Real Madrid",
                    label="Real Madrid",
                    fill_color=ft.Colors.GREY,
                ),
                ft.Radio(
                    value="Juventus",
                    label="Juventus",
                    fill_color=ft.Colors.BLACK,
                ),
                ft.Radio(
                    value="Arsenal",
                    label="Arsenal",
                    fill_color=ft.Colors.RED,
                ),
            ]
        ),
        on_change=radiogroup_changed,
    )

    page.add(
        ft.Text("Select your favourite football team is:"),
        radio_group,
        text,
    )


if __name__ == "__main__":
    ft.run(main)
