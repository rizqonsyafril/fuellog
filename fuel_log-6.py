# === Stage 6: Связи между сущностями ===
# Project: FuelLog
from datetime import datetime


class Trip:
    def __init__(self, fill_up_id, start_mileage, end_mileage):
        self.fill_up_id = fill_up_id
        self.start_mileage = start_mileage
        self.end_mileage = end_mileage

    def distance(self):
        return self.end_mileage - self.start_mileage


class FillUp:
    def __init__(self, date, liters, price, mileage):
        self.date = date
        self.liters = liters
        self.price = price
        self.mileage = mileage

    def trips(self):
        return [t for t in ALL_TRIPS if t.fill_up_id == self.id]


ALL_TRIPS = []


def get_trips_for_fill_up(fill_up):
    return [t for t in ALL_TRIPS if t.fill_up_id == fill_up.id]


def is_consistent(fill_up):
    trips = get_trips_for_fill_up(fill_up)
    return len(trips) > 0


def average_consumption(trips, liters):
    total_distance = 0
    for trip in trips:
        total_distance += trip.distance()
    if total_distance == 0:
        return 0
    return liters / total_distance


def fuel_cost(trips, price):
    total_distance = sum(t.distance() for t in trips)
    if total_distance == 0:
        return 0
    return price * (total_distance / 100)
