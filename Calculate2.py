import flet as ft
import math


class CalcButton(ft.ElevatedButton):
    def __init__(self, text, expand=1, on_click=None, bgcolor=None, color=None):
        super().__init__()
        self.text = text
        self.expand = expand
        self.on_click = on_click
        if bgcolor:
            self.bgcolor = bgcolor
        if color:
            self.color = color


class DigitButton(CalcButton):
    def __init__(self, text, expand=1, on_click=None):
        super().__init__(text, expand, on_click, bgcolor=ft.Colors.WHITE24, color=ft.Colors.WHITE)


class ActionButton(CalcButton):
    def __init__(self, text, on_click=None):
        super().__init__(text, on_click=on_click, bgcolor=ft.Colors.ORANGE, color=ft.Colors.WHITE)


class ExtraActionButton(CalcButton):
    def __init__(self, text, on_click=None):
        super().__init__(text, on_click=on_click, bgcolor=ft.Colors.BLUE_GREY_100, color=ft.Colors.BLACK)


def main(page: ft.Page):
    page.title = "Calc App"
    page.bgcolor = ft.Colors.BLACK
    page.window_width = 400
    page.window_height = 600

    result = ft.Text(value="0", color=ft.Colors.WHITE, size=32, text_align="right")

    expression = {"value": ""}

    # ฟังก์ชันกดปุ่ม
    def button_click(e):
        text = e.control.text
        if text == "AC":
            expression["value"] = ""
            result.value = "0"
        elif text == "=":
            try:
                result.value = str(eval(expression["value"]))
                expression["value"] = result.value
            except:
                result.value = "Error"
                expression["value"] = ""
        elif text == "x²":
            try:
                value = float(expression["value"]) if expression["value"] else 0
                result.value = str(value**2)
                expression["value"] = result.value
            except:
                result.value = "Error"
                expression["value"] = ""
        elif text == "√x":
            try:
                value = float(expression["value"]) if expression["value"] else 0
                result.value = str(math.sqrt(value))
                expression["value"] = result.value
            except:
                result.value = "Error"
                expression["value"] = ""
        else:
            expression["value"] += text
            result.value = expression["value"]
        page.update()

    # Layout
    page.add(
        ft.Container(
            width=350,
            bgcolor=ft.Colors.BLACK,
            border_radius=ft.border_radius.all(20),
            padding=20,
            content=ft.Column(
                controls=[
                    ft.Row([result]),
                    ft.Row(
                        controls=[
                            ExtraActionButton("AC", on_click=button_click),
                            ExtraActionButton("+/-", on_click=button_click),
                            ExtraActionButton("%", on_click=button_click),
                            ActionButton("/", on_click=button_click),
                        ]
                    ),
                    ft.Row(
                        controls=[
                            DigitButton("7", on_click=button_click),
                            DigitButton("8", on_click=button_click),
                            DigitButton("9", on_click=button_click),
                            ActionButton("*", on_click=button_click),
                        ]
                    ),
                    ft.Row(
                        controls=[
                            DigitButton("4", on_click=button_click),
                            DigitButton("5", on_click=button_click),
                            DigitButton("6", on_click=button_click),
                            ActionButton("-", on_click=button_click),
                        ]
                    ),
                    ft.Row(
                        controls=[
                            DigitButton("1", on_click=button_click),
                            DigitButton("2", on_click=button_click),
                            DigitButton("3", on_click=button_click),
                            ActionButton("+", on_click=button_click),
                        ]
                    ),
                    ft.Row(
                        controls=[
                            DigitButton("0", expand=2, on_click=button_click),
                            DigitButton(".", on_click=button_click),
                            ActionButton("=", on_click=button_click),
                        ]
                    ),
                    ft.Row(  # ปุ่มวิทยาศาสตร์
                        controls=[
                            ExtraActionButton("x²", on_click=button_click),
                            ExtraActionButton("√x", on_click=button_click),
                        ]
                    ),
                ]
            ),
        )
    )


ft.app(main)
