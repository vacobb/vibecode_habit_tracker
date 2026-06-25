from datetime import datetime, timedelta


class StreakManager:

    @staticmethod
    def calculate_streak(data):

        streak = 0

        current_date = datetime.today()

        while True:

            date_string = current_date.strftime("%Y-%m-%d")

            found = False

            for month_data in data.values():

                if date_string in month_data:

                    day_data = month_data[date_string]

                    habits = day_data.get("habits", [])

                    if habits and all(h["completed"] for h in habits):
                        found = True

            if found:
                streak += 1
                current_date -= timedelta(days=1)

            else:
                break

        return streak