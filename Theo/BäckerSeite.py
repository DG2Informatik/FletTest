import flet as ft


def main(page: ft.Page) -> None:
    page.add(
        ft.Text("Hallo vom P-Seminar!", size=32),
        ft.Text("Meine erste eigene Seite."),
    )

if __name__ == "__main__":
    ft.run(main)