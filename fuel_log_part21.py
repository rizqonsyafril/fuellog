# === Stage 21: Просмотр истории ===
# Project: FuelLog
fuel_log.fuel_record_view.py

from datetime import date


def format_fuel_record(record):
    """Форматировать запись «заправка» в компактное текстовое представление.

    Возвращает строку вида:
        '2024-05-14 | 42.5 л | 54.90 руб/л | пробег 48120 | 2331 руб'

    Параметры:
        record (dict) — словарь с полями:
            'date' (date) — дата заправки
            'liters' (float) — количество литров
            'price' (float) — цена за литр
            'odometer' (int) — пробег на момент заправки
    """
    spent = round(record['liters'] * record['price'], 2)
    return (
        f"{record['date']} | "
        f"{record['liters']:.1f} л | "
        f"{record['price']:.2f} руб/л | "
        f"пробег {record['odometer']} | "
        f"{spent:.0f} руб"
    )


def summarize_record(record):
    """Сформировать краткую строку-сводку для одной заправки.

    Возвращает строку вида:
        '2024-05-14: 42.5 л по 54.90 руб/л, итого 2331 руб'

    Параметры:
        record (dict) — словарь с полями:
            'date' (date) — дата заправки
            'liters' (float) — количество литров
            'price' (float) — цена за литр
            'odometer' (int) — пробег на момент заправки
    """
    spent = round(record['liters'] * record['price'], 2)
    return (
        f"{record['date']}: "
        f"{record['liters']:.1f} л по {record['price']:.2f} руб/л, "
        f"итого {spent:.0f} руб"
    )


if __name__ == '__main__':
    sample = {
        'date': date(2024, 5, 14),
        'liters': 42.5,
        'price': 54.90,
        'odometer': 48120,
    }
    print(format_fuel_record(sample))
    print(summarize_record(sample))
