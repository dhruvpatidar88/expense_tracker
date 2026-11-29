# validation.py - functions to check user input
import math
from datetime import datetime

CATEGORIES = ["Food", "Travel", "Shopping", "Study", "Other"]


def parse_amount(text):
    # returns a float if the text is a positive number, otherwise None
    try:
        value = float(text)
    except ValueError:
        return None
    if not math.isfinite(value):
        return None  # rejects nan and inf
    value = round(value, 2)
    if value <= 0:
        return None
    return value


def get_amount(prompt):
    while True:
        value = parse_amount(input(prompt))
        if value is None:
            print("Invalid amount! Please enter a number greater than 0.")
        else:
            return value


def get_date():
    while True:
        text = input("Date (YYYY-MM-DD, press Enter for today): ").strip()
        if text == "":
            return datetime.now().strftime("%Y-%m-%d")
        try:
            parsed = datetime.strptime(text, "%Y-%m-%d")
            return parsed.strftime("%Y-%m-%d")  # saves 2026-1-5 as 2026-01-05
        except ValueError:
            print("Invalid date format, example: 2026-11-25")


def get_category():
    for i in range(len(CATEGORIES)):
        print(i + 1, CATEGORIES[i])
    while True:
        choice = input("Choose a category number: ")
        if choice.isdigit() and 1 <= int(choice) <= len(CATEGORIES):
            return CATEGORIES[int(choice) - 1]
        print("Please choose a number from the list.")
