# === Stage 20: История изменений ===
# Project: FuelLog
from datetime import datetime


class HistoryEntry:
    def __init__(self, date, description):
        self.date = date
        self.description = description

    def __str__(self):
        return f"{self.date} — {self.description}"


class FuelRefill:
    def __init__(self, date, liters, price, mileage):
        self.date = date
        self.liters = liters
        self.price = price
        self.mileage = mileage
        self.history = []

    def add_history(self, description):
        self.history.append(HistoryEntry(datetime.now().strftime("%Y-%m-%d %H:%M"), description))

    def update_history(self, date, description):
        for entry in self.history:
            if entry.date == date:
                entry.description = description
                return
        self.history.append(HistoryEntry(date, description))

    def get_history(self):
        return list(self.history)

    def __str__(self):
        return (
            f"Заправка {self.date}: {self.liters} л, "
            f"{self.price} руб/л, пробег {self.mileage} км"
        )
