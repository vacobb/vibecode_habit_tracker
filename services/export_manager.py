import csv
from pathlib import Path


class ExportManager:

    EXPORT_FOLDER = Path("data/exports")

    @classmethod
    def export_month(cls, month_key, month_data):

        cls.EXPORT_FOLDER.mkdir(
            parents=True,
            exist_ok=True
        )

        filename = (
            cls.EXPORT_FOLDER /
            f"{month_key}_habit_report.csv"
        )

        with open(
            filename,
            "w",
            newline="",
            encoding="utf-8"
        ) as file:

            writer = csv.writer(file)

            writer.writerow([
                "Date",
                "Mood",
                "Habit",
                "Completed"
            ])

            for date, data in month_data.items():

                mood = data.get(
                    "mood",
                    ""
                )

                for habit in data.get(
                        "habits",
                        []):

                    writer.writerow([
                        date,
                        mood,
                        habit["name"],
                        habit["completed"]
                    ])

        return filename