# === Stage 7: Генерация идентификаторов ===
# Project: FuelLog
import uuid
import string

PROJECT_PREFIX = "fuellog"


def _is_valid_uuid_token(token: str) -> bool:
    if not token:
        return False
    alphabet = string.ascii_lowercase + string.digits
    return all(char in alphabet for char in token)


def generate_unique_id(value: str, existing_ids: set | None = None) -> str:
    existing_ids = existing_ids if existing_ids is not None else set()
    base_token = "".join(char for char in value.lower() if char.isalnum())

    def candidate(token: str) -> str:
        return f"{PROJECT_PREFIX}-{token}"

    token = base_token
    attempt = 1
    while True:
        if token not in existing_ids and _is_valid_uuid_token(token):
            return candidate(token)
        token = f"{base_token}-{attempt}"
        attempt += 1


def make_id(value: str, existing_ids: set | None = None) -> str:
    return generate_unique_id(value, existing_ids)


if __name__ == "__main__":
    ids = set()
    print(make_id("Заправка АЗС"))
    ids.add(make_id("Заправка АЗС"))
    print(make_id("Заправка АЗС"))
    print(make_id("Поездка 123"))
    print(make_id("Поездка 123", existing_ids=ids))
    print(make_id("", existing_ids=ids))
    print(make_id("!!!@@@###", existing_ids=ids))
