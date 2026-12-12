# === Stage 13: Постраничный вывод ===
# Project: FuelLog
import argparse
from typing import List, Tuple

PageData = Tuple[List[dict], int, int]


def paginate(records: List[dict], page: int, page_size: int) -> PageData:
    """Разбивает список записей о заправках на страницы.

    page и page_size — 1-индексированный номер страницы и её размер.
    Возвращает кортеж (список записей, текущая страница (1-индекс),
    общее число страниц).
    """
    if page < 1:
        page = 1
    if page_size < 1:
        page_size = 1
    total_pages = (len(records) + page_size - 1) // page_size
    if total_pages < 1:
        total_pages = 1
    if page > total_pages:
        page = total_pages
    start = (page - 1) * page_size
    end = start + page_size
    return records[start:end], page, total_pages


def format_page(page_data: PageData) -> str:
    records, current_page, total_pages = page_data
    if total_pages < 2:
        return f"Записей: {len(records)} | Страниц: {total_pages}"
    return (f"Записей: {len(records)} | Страница {current_page} "
            f"из {total_pages} | Записей на странице: {len(records)}")


def parse_args(argv: List[str]) -> argparse.Namespace:
    parser = argparse.ArgumentParser(
        description="Пагинация списка записей о заправках FuelLog.")
    parser.add_argument("records", type=str,
                        help="JSON-список записей о заправках.")
    parser.add_argument("--page", type=int, default=1,
                        help="Номер страницы (1-индексированный).")
    parser.add_argument("--page-size", type=int, default=10,
                        help="Размер страницы.")
    return parser.parse_args(argv)


def main(argv: List[str]) -> None:
    args = parse_args(argv)
    import json
    with open(args.records, "r", encoding="utf-8") as fh:
        records = json.load(fh)
    page_data = paginate(records, args.page, args.page_size)
    print(format_page(page_data))


if __name__ == "__main__":
    main([])
