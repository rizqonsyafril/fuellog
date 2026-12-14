# === Stage 14: Быстрые фильтры ===
# Project: FuelLog
from datetime import date, timedelta


def _parse_date(value):
    if value is None:
        return None
    if isinstance(value, date):
        return value
    text = str(value).strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y", "%Y/%m/%d"):
        try:            return date.fromisoformat(text[:10])
        except ValueError:
            continue
    try:
        return date.fromisoformat(text[:10])
    except ValueError:
        return None


def today_filter(records, ref_date=None):
    if ref_date is None:
        ref_date = date.today()
    ref_date = _parse_date(ref_date)
    result = []
    for record in records:
        fill_date = _parse_date(getattr(record, "date", None))
        if fill_date is not None and fill_date == ref_date:
            result.append(record)
    return result


def this_week_filter(records, ref_date=None):
    if ref_date is None:
        ref_date = date.today()
    ref_date = _parse_date(ref_date)
    monday = ref_date - timedelta(days=ref_date.weekday())
    sunday = monday + timedelta(days=6)
    result = []
    for record in records:
        fill_date = _parse_date(getattr(record, "date", None))
        if fill_date is not None and monday <= fill_date <= sunday:
            result.append(record)
    return result


def overdue_filter(records, ref_date=None):
    if ref_date is None:
        ref_date = date.today()
    ref_date = _parse_date(ref_date)
    result = []
    for record in records:
        fill_date = _parse_date(getattr(record, "date", None))
        if fill_date is not None and fill_date < ref_date:
            result.append(record)
    return result


if __name__ == "__main__":
    from datetime import datetime

    sample = [
        {"date": "2024-06-10", "liters": 40, "price": 55.0, "odometer": 12000},
        {"date": "2024-06-15", "liters": 35, "price": 56.0, "odometer": 13500},
        {"date": "2024-06-20", "liters": 38, "price": 54.0, "odometer": 14800},
    ]
    today = datetime.now().date()
    monday = today - timedelta(days=today.weekday())
    sample[0]["date"] = monday
    print("Сегодня:", today_filter(sample, today))
    print("На этой неделе:", this_week_filter(sample, today))
    print("Просроченные:", overdue_filter(sample, today))
