# === Stage 12: Группировка ===
# Project: FuelLog
from collections import Counter


def group_by_liters(records):
    grouped = {}
    for record in records:
        liters = record["liters"]
        grouped.setdefault(liters, []).append(record)
    return grouped


def count_by_liters(records):
    return Counter(record["liters"] for record in records)


if __name__ == "__main__":
    sample = [
        {"date": "2024-01-01", "liters": 40, "price": 55.0, "mileage": 1000},
        {"date": "2024-01-05", "liters": 40, "price": 56.0, "mileage": 2000},
        {"date": "2024-01-10", "liters": 60, "price": 57.0, "mileage": 3000},
        {"date": "2024-01-15", "liters": 40, "price": 58.0, "mileage": 4000},
    ]

    grouped = group_by_liters(sample)
    counts = count_by_liters(sample)

    for liters in sorted(counts):
        print(f"{liters} литров: {counts[liters]} заправка(ек)")

    for liters, records in grouped.items():
        print(f"Группа {liters} л: {len(records)} записей")
