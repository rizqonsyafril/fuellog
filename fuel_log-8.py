# === Stage 8: Фильтрация записей ===
# Project: FuelLog
def filter_records(records, min_liters=None, max_liters=None,
                   start_date=None, end_date=None):
    result = []
    for record in records:
        liters = record.get("liters")
        date_str = record.get("date")
        if min_liters is not None and liters < min_liters:
            continue
        if max_liters is not None and liters > max_liters:
            continue
        if start_date is not None and date_str < start_date:
            continue
        if end_date is not None and date_str > end_date:
            continue
        result.append(record)
    return result
