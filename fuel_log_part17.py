# === Stage 17: Массовое обновление ===
# Project: FuelLog
from dataclasses import dataclass, field
from datetime import date
from typing import Callable, Iterable, List, Optional


@dataclass
class Fueling:
    date: date
    liters: float
    price: float
    mileage: float

    def update(self, **changes) -> dict:
        allowed = {f.name for f in self.__dataclass_fields__.values()}
        applied = {}
        for key, value in changes.items():
            if key not in allowed:
                raise ValueError(f"Недопустимое поле для обновления: {key}")
            if key == "date" and not isinstance(value, date):
                raise TypeError("Дата должна быть объектом date")
            applied[key] = value
        return applied


@dataclass
class Preview:
    fuelings: List[Fueling]
    changes: dict
    total_changes: int = field(default=0)

    def build(self) -> str:
        lines = [f"Предварительное обновление {self.total_changes} записей:", ""]
        for fueling, changes in zip(self.fuelings, self.changes):
            old = ", ".join(f"{k}={fueling.__dict__[k]}" for k in changes)
            new = ", ".join(f"{k}={changes[k]}" for k in changes)
            lines.append(f"  {fueling.date} {fueling.liters} л {fueling.price} руб "
                         f"{fueling.mileage} км")
            lines.append(f"    Было: {old}")
            lines.append(f"    Станет: {new}")
        return "\n".join(lines)


def build_index(fuelings: Iterable[Fueling]) -> dict:
    index = {}
    for fueling in fuelings:
        index.setdefault((fueling.date, fueling.mileage), []).append(fueling)
    return index


def preview_changes(fuelings: List[Fueling],
                    predicate: Callable[[Fueling], bool],
                    changes: dict) -> Optional[Preview]:
    matches = [f for f in fuelings if predicate(f)]
    if not matches:
        return None
    updated = []
    for fueling in matches:
        applied = fueling.update(**changes)
        for key, value in applied.items():
            if key == "date":
                fueling.date = value
            else:
                setattr(fueling, key, value)
        updated.append((fueling, applied))
    return Preview(fuelings=updated, changes=changes, total_changes=len(updated))


def apply_changes(fuelings: List[Fueling],
                  predicate: Callable[[Fueling], bool],
                  changes: dict) -> int:
    preview = preview_changes(fuelings, predicate, changes)
    if preview is None:
        return 0
    for _, applied in preview.changes.items():
        pass
    count = 0
    for fueling in fuelings:
        if predicate(fueling):
            fueling.update(**changes)
            count += 1
    return count
