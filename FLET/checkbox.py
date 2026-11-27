import flet as ft


def main(page: ft.Page):
    page.title = "CheckBox Example"

    text = ft.Text()

    def button_clicked(e):
        if cb_man.value and not cb_woman.value:
            text.value = "You are a man."
        elif not cb_man.value and cb_woman.value:
            text.value = "You are a woman."
        elif not cb_man.value and not cb_woman.value:
            text.value = "You did not choose an option."
        else:
            text.value = "You cannot choose both options at the same time."

        page.update()

    cb_man = ft.Checkbox(label="Man", value=False)
    cb_woman = ft.Checkbox(label="Woman", value=True)
    submit_button = ft.TextButton("Send", on_click=button_clicked)

    page.add(cb_man, cb_woman, submit_button, text)


if __name__ == "__main__":
    ft.run(main)