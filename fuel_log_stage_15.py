# === Stage 15: Поиск дубликатов ===
# Project: FuelLog
def normalize_date(value):
    if isinstance(value, datetime):
        return value.date().isoformat()
    if isinstance(value, str):
        cleaned = value.strip()
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%m/%d/%Y"):
            try:
                return datetime.strptime(cleaned, fmt).date().isoformat()
            except ValueError:
                continue
    return str(value)


def normalize_number(value):
    if isinstance(value, (int, float)):
        return round(float(value), 6)
    if isinstance(value, str):
        cleaned = value.strip().replace(",", ".").replace(" ", "")
        try:
            return round(float(cleaned), 6)
        except ValueError:
            return None
    return None


def normalize_fill(value):
    if value is None:
        return None
    if isinstance(value, dict):
        return normalize_fill(value.get("fill"))
    if isinstance(value, list):
        return [normalize_fill(item) for item in value]
    return normalize_fill(value)


def normalize_fill_record(fill):
    if fill is None:
        return None
    if isinstance(fill, dict):
        return {
            "date": normalize_date(fill.get("date")),
            "liters": normalize_number(fill.get("liters")),
            "price": normalize_number(fill.get("price")),
            "mileage": normalize_number(fill.get("mileage")),
        }
    return None


def normalize_fill_set(fills):
    if fills is None:
        return None
    if isinstance(fills, dict):
        return normalize_fill_record(fills["fill"])
    if isinstance(fills, list):
        return [normalize_fill_record(item) for item in fills]
    return normalize_fill_record(fills)


def normalize_fill_signature(fill):
    normalized = normalize_fill_record(fill)
    if normalized is None:
        return None
    return (
        normalized.get("date"),
        normalized.get("liters"),
        normalized.get("price"),
        normalized.get("mileage"),
    )


def find_duplicate_fills(fills):
    if not isinstance(fills, list):
        return []
    signatures = {}
    for fill in fills:
        signature = normalize_fill_signature(fill)
        if signature is None:
            continue
        if signature not in signatures:
            signatures[signature] = []
        signatures[signature].append(fill)
    duplicates = []
    for signature, occurrences in signatures.items():
        if len(occurrences) > 1:
            duplicates.extend(occurrences)
    return duplicates
