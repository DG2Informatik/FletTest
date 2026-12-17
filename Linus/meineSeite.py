import flet as ft


def main(page: ft.Page) -> None:
    page.title = "Meine eigene Seite"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER

    state = {"brown": False}

    text = ft.Text("Hallo von Joseph", size=32, weight=ft.FontWeight.BOLD)
    button = ft.Button("Wechsel zu Braun")

    def toggle(e: ft.ControlEvent) -> None:
        state["brown"] = not state["brown"]
        if state["brown"]:
            page.bgcolor = ft.Colors.BROWN_100
            button.text = "Wechsel zu Weiß"
            text.value = "Joseph stinkt gewaltig #Pissourscheißer"
        else:
            page.bgcolor = ft.Colors.WHITE
            button.text = "Wechsel zu Braun"
            text.value = "Hallo von Joseph"

    button.on_click = toggle
    page.bgcolor = ft.Colors.WHITE
    page.add(
        text,
        button,
    )


if __name__ == "__main__":
    ft.run(lambda page: main(page))
