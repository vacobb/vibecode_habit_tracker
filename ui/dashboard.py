import customtkinter as ctk

from datetime import datetime
from tkinter import messagebox

from services.data_manager import DataManager
from services.streak_manager import StreakManager
from services.export_manager import (
    ExportManager
)

from ui.calendar_view import CalendarView
from ui.chart_view import ChartView
from ui.widgets import RoundedCard
from ui.widgets import HoverButton


class Dashboard:

    def __init__(self, root):

        self.root = root

        self.data = DataManager.load()

        self.current_month = datetime.now().strftime("%Y-%m")

        self.selected_day = datetime.now().strftime("%Y-%m-%d")

        self.habit_entries = []

        self.habit_colors = []

        self.dark_mode = False

        self.build_ui()

    def build_ui(self):

        self.main_card = RoundedCard(
            self.root
        )

        self.main_card.pack(
            fill="both",
            expand=True,
            padx=20,
            pady=20
        )

        title = ctk.CTkLabel(
            self.main_card,
            text="Habit & Mood Tracker",
            font=("Segoe UI", 28, "bold")
        )

        title.pack(pady=15)

        self.build_month_selector()
        self.build_habits()
        self.build_mood_tracker()
        self.build_calendar()
        self.build_stats()
        self.build_chart_section()
        self.build_buttons()

    def build_calendar(self):

        section = RoundedCard(
            self.main_card
        )

        section.pack(
            fill="x",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            section,
            text="Monthly Calendar",
            font=("Segoe UI", 18, "bold")
        ).pack(
            pady=10
        )

        self.calendar_view = CalendarView(
            section,
            self
        )

        self.calendar_view.pack(
            padx=10,
            pady=10
        )

        self.refresh_calendar()

    def refresh_calendar(self):

        year, month = map(
            int,
            self.month_var.get().split("-")
        )

        month_data = self.data.get(
            self.month_var.get(),
            {}
        )

        self.calendar_view.build_calendar(
            year,
            month,
            month_data
        )

    def load_day(self, date_string):

        self.selected_day = date_string

        month_key = date_string[:7]

        if month_key not in self.data:
            return

        if date_string not in self.data[
                month_key]:
            return

        day_data = self.data[
            month_key
        ][date_string]

        self.mood_var.set(
            day_data.get(
                "mood",
                "🙂 Good"
            )
        )

        habits = day_data.get(
            "habits",
            []
        )

        for i, (
                entry,
                completed_var
        ) in enumerate(
            self.habit_entries
        ):

            if i < len(habits):

                entry.delete(
                    0,
                    "end"
                )

                entry.insert(
                    0,
                    habits[i]["name"]
                )

                completed_var.set(
                    habits[i]["completed"]
                )

            else:

                entry.delete(
                    0,
                    "end"
                )

                completed_var.set(
                    False
                )
    
    def build_month_selector(self):

        frame = ctk.CTkFrame(
            self.main_card,
            fg_color="transparent"
        )

        frame.pack(pady=10)

        ctk.CTkLabel(
            frame,
            text="Month:"
        ).pack(side="left", padx=5)

        self.month_var = ctk.StringVar(
            value=self.current_month
        )

        month_box = ctk.CTkComboBox(
            frame,
            values=self.generate_months(),
            variable=self.month_var,
            command=self.load_month
        )

        month_box.pack(side="left")

    def generate_months(self):

        months = []

        current_year = datetime.now().year

        for year in range(
                current_year - 2,
                current_year + 3):

            for month in range(1, 13):

                months.append(
                    f"{year}-{month:02}"
                )

        return months

    def build_habits(self):

        section = RoundedCard(
            self.main_card
        )

        section.pack(
            fill="x",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            section,
            text="Habits",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=10)

        colors = [
            "#7A8F7B",
            "#9DAF96",
            "#B4C2AA",
            "#C8D0B8",
            "#8A7F72"
        ]

        for i in range(5):

            row = ctk.CTkFrame(
                section,
                fg_color="transparent"
            )

            row.pack(fill="x", pady=5)

            habit_name = ctk.CTkEntry(
                row,
                width=200,
                placeholder_text=f"Habit {i+1}"
            )

            habit_name.pack(
                side="left",
                padx=5
            )

            complete_var = ctk.BooleanVar()

            checkbox = ctk.CTkCheckBox(
                row,
                text="Done",
                variable=complete_var,
                command=self.auto_save
            )

            checkbox.pack(
                side="left",
                padx=10
            )

            color_display = ctk.CTkLabel(
                row,
                text="●",
                text_color=colors[i]
            )

            color_display.pack(side="left")

            self.habit_entries.append(
                (
                    habit_name,
                    complete_var
                )
            )

            self.habit_colors.append(
                colors[i]
            )

    def build_mood_tracker(self):

        section = RoundedCard(
            self.main_card
        )

        section.pack(
            fill="x",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            section,
            text="Mood",
            font=("Segoe UI", 18, "bold")
        ).pack(pady=10)

        self.mood_var = ctk.StringVar(
            value="🙂 Good"
        )

        moods = [
            "😞 Very Low",
            "🙁 Low",
            "😐 Neutral",
            "🙂 Good",
            "😁 Great"
        ]

        mood_box = ctk.CTkComboBox(
            section,
            values=moods,
            variable=self.mood_var,
            command=lambda x: self.auto_save()
        )

        mood_box.pack(pady=10)

    def build_stats(self):

        section = RoundedCard(
            self.main_card
        )

        section.pack(
            fill="x",
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            section,
            text="Current Streak"
        ).pack(pady=5)

        self.streak_label = ctk.CTkLabel(
            section,
            text="0 Days",
            font=("Segoe UI", 22, "bold")
        )

        self.streak_label.pack()

        self.progress = ctk.CTkProgressBar(
            section,
            width=350
        )

        self.progress.pack(
            pady=10
        )

        self.progress.set(0)

    def build_buttons(self):

        frame = ctk.CTkFrame(
            self.main_card,
            fg_color="transparent"
        )

        frame.pack(pady=15)

        HoverButton(
            frame,
            text="Save",
            command=self.save_today
        ).pack(side="left", padx=5)

        HoverButton(
            frame,
            text="Dark Mode",
            command=self.toggle_theme
        ).pack(side="left", padx=5)

        HoverButton(
            frame,
            text="Export CSV",
            command=self.export_csv
        ).pack(
            side="left",
            padx=5
        )

    def toggle_theme(self):

        self.dark_mode = not self.dark_mode

        if self.dark_mode:
            ctk.set_appearance_mode("dark")
        else:
            ctk.set_appearance_mode("light")

    def auto_save(self):

        self.save_today()

    def save_today(self):

        month = self.month_var.get()

        today = self.selected_day

        if month not in self.data:
            self.data[month] = {}

        habits = []

        for index, (
                name_entry,
                completed_var) in enumerate(
                    self.habit_entries):

            name = name_entry.get().strip()

            if name:

                habits.append(
                    {
                        "name": name,
                        "completed":
                        completed_var.get(),
                        "color":
                        self.habit_colors[index]
                    }
                )

        self.data[month][today] = {
            "mood": self.mood_var.get(),
            "habits": habits
        }

        DataManager.save(self.data)

        self.update_statistics()

    def update_statistics(self):

        if not hasattr(self, "streak_label"):
            return

        if not hasattr(self, "progress"):
            return

        streak = StreakManager.calculate_streak(
            self.data
        )

        self.streak_label.configure(
            text=f"{streak} Days"
        )

        completed = 0
        total = 0
        active_days = 0

        month = self.month_var.get()

        if month in self.data:

            for day in self.data[month].values():

                if day["habits"]:
                    active_days += 1

                for habit in day["habits"]:

                    total += 1

                    if habit["completed"]:
                        completed += 1

        progress = 0

        if total:
            progress = completed / total

        self.progress.set(progress)

        self.streak_label.configure(
            text=(
                f"{streak} Days\n"
                f"{active_days} Tracked Days"
            )
        )

        if hasattr(self, "chart_view"):

            month_data = self.data.get(
                self.month_var.get(),
                {}
            )

            self.chart_view.draw_chart(
                month_data
            )

    def load_month(self, value=None):

        self.refresh_calendar()
        self.update_statistics()

    def build_chart_section(self):

        section = RoundedCard(
            self.main_card
        )

        section.pack(
            fill="both",
            expand=True,
            padx=15,
            pady=10
        )

        ctk.CTkLabel(
            section,
            text="Analytics",
            font=("Segoe UI", 18, "bold")
        ).pack(
            pady=10
        )

        self.chart_view = ChartView(
            section
        )

        self.chart_view.pack(
            fill="both",
            expand=True,
            padx=10,
            pady=10
        )

    def export_csv(self):

        month = self.month_var.get()

        if month not in self.data:

            messagebox.showwarning(
                "Export",
                "No data for this month."
            )

            return

        file_path = (
            ExportManager.export_month(
                month,
                self.data[month]
            )
        )

        messagebox.showinfo(
            "Export Successful",
            f"Saved to:\n{file_path}"
        )