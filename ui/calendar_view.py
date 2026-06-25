import calendar
import customtkinter as ctk


class CalendarView(ctk.CTkFrame):

    MOOD_COLORS = {
        "😁 Great": "#5A8F5A",
        "🙂 Good": "#8EBF8E",
        "😐 Neutral": "#B8B8B8",
        "🙁 Low": "#D8A96F",
        "😞 Very Low": "#C56B6B"
    }

    def __init__(
            self,
            master,
            dashboard):

        super().__init__(
            master,
            fg_color="transparent"
        )

        self.dashboard = dashboard

        self.day_buttons = []

    def build_calendar(
            self,
            year,
            month,
            month_data):

        for widget in self.winfo_children():
            widget.destroy()

        weekdays = [
            "Sun",
            "Mon",
            "Tue",
            "Wed",
            "Thu",
            "Fri",
            "Sat"
        ]

        for col, day in enumerate(weekdays):

            label = ctk.CTkLabel(
                self,
                text=day,
                font=("Segoe UI", 12, "bold")
            )

            label.grid(
                row=0,
                column=col,
                padx=3,
                pady=3
            )

        cal = calendar.monthcalendar(
            year,
            month
        )

        for row_index, week in enumerate(
                cal,
                start=1):

            for col_index, day in enumerate(
                    week):

                if day == 0:

                    empty = ctk.CTkLabel(
                        self,
                        text=""
                    )

                    empty.grid(
                        row=row_index,
                        column=col_index,
                        padx=2,
                        pady=2
                    )

                    continue

                date_key = (
                    f"{year}-{month:02}-{day:02}"
                )

                color = "#DDDDDD"

                if date_key in month_data:

                    mood = month_data[
                        date_key
                    ].get(
                        "mood",
                        ""
                    )

                    color = self.MOOD_COLORS.get(
                        mood,
                        "#DDDDDD"
                    )

                button = ctk.CTkButton(
                    self,
                    text=str(day),
                    width=50,
                    height=50,
                    fg_color=color,
                    command=lambda d=date_key:
                    self.dashboard.load_day(d)
                )

                button.grid(
                    row=row_index,
                    column=col_index,
                    padx=3,
                    pady=3
                )

                self.day_buttons.append(
                    button
                )