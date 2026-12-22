# === Stage 16: Слияние записей ===
# Project: FuelLog
from datetime import datetime


def pick_field(value_a, value_b, strategy):
    """Return the chosen value for one field of a record.

    strategy: 'first', 'second', 'max', 'min', 'latest_date', 'earliest_date'.
    """
    if strategy == 'first':
        return value_a
    if strategy == 'second':
        return value_b
    if strategy == 'max':
        return max(value_a, value_b)
    if strategy == 'min':
        return min(value_a, value_b)
    if strategy == 'latest_date':
        return value_b if value_b >= value_a else value_a
    if strategy == 'earliest_date':
        return value_a if value_a <= value_b else value_b
    raise ValueError(f'Unknown strategy: {strategy}')


def merge_records(record_a, record_b, strategies):
    """Merge two fuel records field by field.

    Each key in strategies selects how the corresponding field is chosen
    between record_a and record_b. Only listed fields are merged; the rest
    are taken from record_a.
    """
    merged = dict(record_a)
    for field, strategy in strategies.items():
        if field not in record_a or field not in record_b:
            continue
        merged[field] = pick_field(
            record_a[field], record_b[field], strategy
        )
    return merged


if __name__ == '__main__':
    record_a = {
        'date': datetime(2024, 1, 5),
        'litres': 40.0,
        'price': 55.0,
        'odometer': 12000,
    }
    record_b = {
        'date': datetime(2024, 1, 6),
        'litres': 42.5,
        'price': 58.0,
        'odometer': 12250,
    }

    strategies = {
        'date': 'earliest_date',
        'litres': 'max',
        'price': 'min',
        'odometer': 'max',
    }

    merged = merge_records(record_a, record_b, strategies)
    for key, value in merged.items():
        print(f'{key}: {value}')
