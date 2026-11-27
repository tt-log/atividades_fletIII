
import flet as ft


def main(page: ft.Page):
    page.title = "Switch Example"

    text = ft.Text(value="")

    def button_clicked(e):
        if not c1.value and not c2.value:
            text.value = ""

        elif c1.value and c2.value:
            text.value = ""

        elif c1.value and not c2.value:
            text.value = "I like football!"

        else:
            text.value = "I like basketball!"

        page.update()

    c1 = ft.Switch(label="Football", value=False)
    c2 = ft.Switch(label="Basketball", value=False)

    submit_button = ft.Button(
        content="Send",
        on_click=button_clicked
    )

    page.add(c1, c2, submit_button, text)


if __name__ == "__main__":
    ft.run(main)
