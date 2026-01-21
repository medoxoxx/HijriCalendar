import flet as ft
from utils import get_current_dates
import datetime

def main(page: ft.Page):
    page.title = "التقويم الهجري"
    page.vertical_alignment = ft.MainAxisAlignment.CENTER
    page.horizontal_alignment = ft.CrossAxisAlignment.CENTER
    page.theme_mode = ft.ThemeMode.LIGHT
    page.rtl = True
    page.window_width = 380
    page.window_height = 700
    
    # Enable safe area for mobile notches/status bars
    page.padding = ft.padding.only(top=30, bottom=20) 

    # Fonts
    page.fonts = {
        "Amiri": "https://github.com/google/fonts/raw/main/ofl/amiri/Amiri-Regular.ttf"
    }
    page.theme = ft.Theme(font_family="Amiri")

    current_offset = 0

    def update_calendar(e=None):
        nonlocal current_offset
        if e:
            if e.control.data == "prev":
                current_offset -= 1
            elif e.control.data == "next":
                current_offset += 1
            # Reset
            elif e.control.data == "reset":
                current_offset = 0
        
        dates = get_current_dates(current_offset)
        
        # Update UI Elements
        day_name_text.value = dates["day_name"]
        
        # Gregorian
        g_day_text.value = str(dates["g_day"])
        g_month_text.value = dates["g_month_name"]
        g_year_text.value = str(dates["g_year"])
        
        # Hijri
        h_day_text.value = str(dates["h_day"])
        h_month_text.value = dates["h_month_name"]
        h_year_text.value = str(dates["h_year"])

        page.update()

    # UI Components
    day_name_text = ft.Text(size=30, weight=ft.FontWeight.BOLD, color=ft.Colors.WHITE)
    
    # Gregorian Container
    g_day_text = ft.Text(size=80, weight=ft.FontWeight.BOLD, color=ft.Colors.RED_700)
    g_month_text = ft.Text(size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK54)
    g_year_text = ft.Text(size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.BLACK54)
    
    # Hijri Container
    h_day_text = ft.Text(size=40, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_800)
    h_month_text = ft.Text(size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_700)
    h_year_text = ft.Text(size=20, weight=ft.FontWeight.BOLD, color=ft.Colors.GREEN_700)

    # Tear-off Paper Style Container
    calendar_card = ft.Container(
        content=ft.Column(
            [
                # Header (Day Name)
                ft.Container(
                    content=day_name_text,
                    bgcolor=ft.Colors.RED_600,
                    padding=10,
                    alignment=ft.Alignment(0, 0),
                    border_radius=ft.BorderRadius(top_left=15, top_right=15, bottom_left=0, bottom_right=0),
                ),
                # Body (Gregorian Big Num)
                ft.Container(
                    content=ft.Column(
                        [
                            g_day_text,
                            ft.Row([g_month_text, g_year_text], alignment=ft.MainAxisAlignment.CENTER),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                        spacing=0
                    ),
                    padding=20,
                    alignment=ft.Alignment(0, 0),
                    bgcolor=ft.Colors.WHITE,
                ),
                ft.Divider(height=1, color=ft.Colors.GREY_300),
                # Footer (Hijri)
                ft.Container(
                    content=ft.Column(
                        [
                            ft.Text("التاريخ الهجري", size=14, color=ft.Colors.GREY),
                            ft.Row([h_day_text, h_month_text, h_year_text], alignment=ft.MainAxisAlignment.CENTER, spacing=10),
                        ],
                        horizontal_alignment=ft.CrossAxisAlignment.CENTER
                    ),
                    padding=15,
                    bgcolor=ft.Colors.GREEN_50,
                    border_radius=ft.BorderRadius(top_left=0, top_right=0, bottom_left=15, bottom_right=15),
                ),
            ],
            spacing=0,
        ),
        width=320,
        bgcolor=ft.Colors.WHITE,
        border_radius=ft.BorderRadius(15, 15, 15, 15),
        shadow=ft.BoxShadow(
            spread_radius=1,
            blur_radius=15,
            color=ft.Colors.BLUE_GREY_300,
            offset=ft.Offset(0, 5),
        )
    )

    # Controls
    controls = ft.Row(
        [
            ft.IconButton(ft.Icons.ARROW_BACK_IOS, on_click=update_calendar, data="prev"),
            ft.TextButton("اليوم", on_click=update_calendar, data="reset"),
            ft.IconButton(ft.Icons.ARROW_FORWARD_IOS, on_click=update_calendar, data="next"),
        ],
        alignment=ft.MainAxisAlignment.CENTER
    )

    # Use SafeArea for mobile
    page.add(
        ft.SafeArea(
            ft.Column(
                [
                    calendar_card,
                    ft.Container(height=20),
                    controls
                ],
                horizontal_alignment=ft.CrossAxisAlignment.CENTER,
                alignment=ft.MainAxisAlignment.CENTER
            )
        )
    )

    update_calendar()

ft.app(target=main)
