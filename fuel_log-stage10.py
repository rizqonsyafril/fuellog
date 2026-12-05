# === Stage 10: Поиск по нескольким словам ===
# Project: FuelLog
import re
from datetime import datetime


def normalize(text):
    return re.sub(r"[^a-zа-яё0-9]+", " ", text.lower()).strip()


def parse_query(query):
    tokens = normalize(query).split()
    required = []
    excluded = []
    for token in tokens:
        if token.startswith("-"):
            excluded.append(token[1:])
        else:
            required.append(token)
    return required, excluded


def find_fills(fills, query):
    required, excluded = parse_query(query)
    results = []
    for fill in fills:
        if excluded:
            haystack = f"{fill.date} {fill.liters} {fill.price} {fill.odometer}"
            haystack = normalize(haystack)
            if any(word in haystack for word in excluded):
                continue
        if all(word in query_text(fill) for word in required):
            results.append(fill)
    return results


def query_text(fill):
    return f"{fill.date} {fill.liters} {fill.price} {fill.odometer}"


def filter_by_date(fills, start=None, end=None):
    results = []
    for fill in fills:
        date = datetime.strptime(fill.date, "%Y-%m-%d").date()
        if start and date < start:
            continue
        if end and date > end:
            continue
        results.append(fill)
    return results


def search_fills(fills, query, start=None, end=None):
    matches = find_fills(fills, query)
    if start or end:
        matches = filter_by_date(matches, start, end)
    return matches


class Fill:
    def __init__(self, date, liters, price, odometer):
        self.date = date
        self.liters = liters
        self.price = price
        self.odometer = odometer

    def __repr__(self):
        return f"Fill(date={self.date}, liters={self.liters}, price={self.price}, odometer={self.odometer})"


def demo():
    fills = [
        Fill("2024-01-05", 40, 45.5, 12000),
        Fill("2024-02-10", 35, 46.0, 15000),
        Fill("2024-03-15", 50, 44.9, 18000),
    ]
    print(search_fills(fills, "40 -18000"))
    print(search_fills(fills, "2024-03 18000"))


if __name__ == "__main__":
    demo()
