# === Stage 9: Сортировка записей ===
# Project: FuelLog
def sort_by_date(records, order="asc"):
    return sorted(records, key=lambda r: r["date"], reverse=(order == "desc"))


def sort_by_created(records, order="asc"):
    return sorted(records, key=lambda r: r["created_at"], reverse=(order == "desc"))


def sort_records(records, by_field, order="asc"):
    if by_field == "date":
        return sort_by_date(records, order)
    if by_field == "created_at":
        return sort_by_created(records, order)
    return sorted(records, key=lambda r: r.get(by_field, ""), reverse=(order == "desc"))


def sort_records_inplace(records, by_field, order="asc"):
    records[:] = sort_records(records, by_field, order)


if __name__ == "__main__":
    demo = [
        {"date": "2024-03-10", "created_at": "2024-03-10T09:00:00", "liters": 40},
        {"date": "2024-01-05", "created_at": "2024-01-05T08:30:00", "liters": 30},
        {"date": "2024-02-20", "created_at": "2024-02-20T18:15:00", "liters": 25},
    ]
    print(sort_records(demo, "date", "asc"))
    print(sort_records(demo, "created_at", "desc"))
