import flet as ft


def main(page: ft.Page) -> None:
    page.title = "Meine eigene Seite"
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.add(
        ft.Text("Hallo vom P-Seminar!", size=32, weight=ft.FontWeight.BOLD),
        ft.Text("Meine erste eigene Seite."),
    )


if __name__ == "__main__":
    print("Hallo")
    ft.run(lambda page: main(page))