import json
import os


def initialize_file(filename):
    if not os.path.exists(filename):
        with open(filename, "w") as file:
            json.dump([], file, indent=4)


def load_data(filename):
    initialize_file(filename)

    try:
        with open(filename, "r") as file:
            return json.load(file)

    except (json.JSONDecodeError, FileNotFoundError):
        save_data(filename, [])
        return []


def save_data(filename, data):
    with open(filename, "w") as file:
        json.dump(data, file, indent=4)