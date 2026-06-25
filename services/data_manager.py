import json
from pathlib import Path

DATA_FILE = Path("data/tracker_data.json")


class DataManager:

    @staticmethod
    def load():

        try:
            with open(DATA_FILE, "r") as file:
                return json.load(file)

        except (FileNotFoundError, json.JSONDecodeError):
            return {}

    @staticmethod
    def save(data):

        with open(DATA_FILE, "w") as file:
            json.dump(data, file, indent=4)