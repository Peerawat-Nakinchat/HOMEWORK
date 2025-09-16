import flet as ft

def main(page: ft.Page):
    page.title = "บันทึกข้อมูล"
    page.bgcolor = ft.Colors.BLUE_GREY_50
    page.window_width = 500
    page.window_height = 500

    # ช่องกรอกข้อมูล
    name_field = ft.TextField(label="ชื่อ-นามสกุล", width=300)
    phone_field = ft.TextField(label="เบอร์โทรศัพท์", width=300, keyboard_type=ft.KeyboardType.PHONE)
    team_field = ft.TextField(label="ชื่อทีม", width=300)

    # ข้อความแจ้งผล
    message = ft.Text(value="", size=16, weight=ft.FontWeight.BOLD)

    # ตรวจสอบความถูกต้องของข้อมูล
    def validate_fields():
        if not name_field.value or len(name_field.value.strip()) < 2 or name_field.value.isnumeric():
            return "❌ กรุณากรอกชื่อ-นามสกุลให้ถูกต้อง"
        if not phone_field.value.isdigit() or len(phone_field.value) not in (9, 10):
            return "❌ กรุณากรอกเบอร์โทรศัพท์ให้ถูกต้อง (9-10 หลัก)"
        if not team_field.value.strip():
            return "❌ กรุณากรอกชื่อทีม"
        return None

    # ฟังก์ชันกดบันทึก
    def save_data(e):
        error = validate_fields()
        if error:
            message.value = error
            message.color = ft.Colors.RED
        else:
            message.value = "✅ บันทึกแล้ว"
            message.color = ft.Colors.GREEN
            # reset form หลังบันทึก
            name_field.value = ""
            phone_field.value = ""
            team_field.value = ""
        page.update()

    # ปุ่มบันทึก
    save_button = ft.ElevatedButton(
        text="บันทึก",
        bgcolor=ft.Colors.BLUE,
        color=ft.Colors.WHITE,
        width=150,
        on_click=save_data,
    )

    # Layout (อยู่กลางจอ)
    page.add(
        ft.Row(
            alignment=ft.MainAxisAlignment.CENTER,
            vertical_alignment=ft.CrossAxisAlignment.CENTER,
            expand=True,
            controls=[
                ft.Column(
                    horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                    controls=[
                        ft.Text("ฟอร์มบันทึกข้อมูล", size=24, weight=ft.FontWeight.BOLD, color=ft.Colors.BLUE_GREY_900),
                        ft.Divider(height=20, thickness=1, color=ft.Colors.BLUE_GREY_200),
                        name_field,
                        phone_field,
                        team_field,
                        ft.Container(height=20),
                        save_button,
                        ft.Container(height=20),
                        message,
                    ],
                )
            ],
        )
    )


ft.app(main)
