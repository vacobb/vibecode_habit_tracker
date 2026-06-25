import customtkinter as ctk

from matplotlib.figure import Figure
from matplotlib.backends.backend_tkagg import (
    FigureCanvasTkAgg
)


class ChartView(ctk.CTkFrame):

    def __init__(
            self,
            master):

        super().__init__(
            master,
            fg_color="transparent"
        )

        self.figure = Figure(
            figsize=(6, 3),
            dpi=100
        )

        self.axis = self.figure.add_subplot(
            111
        )

        self.canvas = FigureCanvasTkAgg(
            self.figure,
            self
        )

        self.canvas.get_tk_widget().pack(
            fill="both",
            expand=True
        )

    def draw_chart(
            self,
            month_data):

        self.axis.clear()

        habit_counts = {}

        for day_data in month_data.values():

            for habit in day_data.get(
                    "habits",
                    []):

                name = habit["name"]

                if name not in habit_counts:

                    habit_counts[name] = 0

                if habit["completed"]:

                    habit_counts[name] += 1

        if habit_counts:

            self.axis.bar(
                list(
                    habit_counts.keys()
                ),
                list(
                    habit_counts.values()
                )
            )

            self.axis.set_title(
                "Monthly Habit Completion"
            )

            self.axis.set_ylabel(
                "Completed Days"
            )

        self.figure.tight_layout()

        self.canvas.draw()