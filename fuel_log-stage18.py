# === Stage 18: Избранное ===
# Project: FuelLog
fuellog_favorite.py

import datetime


class Fueling:
    def __init__(self, date, liters, price, mileage):
        self.date = date
        self.liters = liters
        self.price = price
        self.mileage = mileage
        self.favorited = False

    def to_dict(self):
        return {
            "date": str(self.date),
            "liters": self.liters,
            "price": self.price,
            "mileage": self.mileage,
            "favorited": self.favorited,
        }


def favorite(fueling):
    """Пометить заправку как избранную."""
    fueling.favorited = True


def unfavorite(fueling):
    """Снять пометку избранного с заправки."""
    fueling.favorited = False


def is_favorited(fueling):
    """Проверить, отмечена ли заправка как избранная."""
    return fueling.favorited


def get_favorite_list(fuelings):
    """Вернуть список избранных заливок."""
    result = []
    for fueling in fuelings:
        if fueling.favorited:
            result.append(fueling)
    return result


if __name__ == "__main__":
    demo_fuelings = [
        Fueling(datetime.date(2024, 1, 1), 40, 50.0, 1000),
        Fueling(datetime.date(2024, 1, 5), 45, 52.0, 1500),
        Fueling(datetime.date(2024, 1, 10), 50, 55.0, 2000),
    ]

    favorite(demo_fuelings[0])
    unfavorite(demo_fuelings[1])

    favorites = get_favorite_list(demo_fuelings)
    for f in favorites:
        print(f.date, f.liters, f.price, f.mileage)

    print(is_favorited(demo_fuelings[0]))
    print(is_favorited(demo_fuelings[1]))
