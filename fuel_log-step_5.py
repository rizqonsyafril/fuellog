# === Stage 5: Связанная сущность ===
# Project: FuelLog
import datetime


class Trip:
    def __init__(self, odometer_start, odometer_end, tank_capacity, fuel_price):
        self.odometer_start = odometer_start
        self.odometer_end = odometer_end
        self.tank_capacity = tank_capacity
        self.fuel_price = fuel_price

    @property
    def distance(self):
        return abs(self.odometer_end - self.odometer_start)

    @property
    def liters_consumed(self):
        return self.tank_capacity

    @property
    def cost(self):
        return self.liters_consumed * self.fuel_price

    @property
    def average_consumption(self):
        if self.distance == 0:
            return 0.0
        return self.liters_consumed / self.distance

    def add_refueling(self, refueling):
        self.liters_consumed += refueling.liters

    def to_dict(self):
        return {
            "odometer_start": self.odometer_start,
            "odometer_end": self.odometer_end,
            "tank_capacity": self.tank_capacity,
            "fuel_price": self.fuel_price,
            "liters_consumed": self.liters_consumed,
        }
