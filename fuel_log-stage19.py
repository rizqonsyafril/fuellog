# === Stage 19: Смена статуса ===
# Project: FuelLog
from datetime import datetime


class FuelingStatus:
    PENDING = "pending"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class FuelingState:
    """Состояние заправки с разрешёнными переходами между статусами."""

    def __init__(self, status=FuelingStatus.PENDING, reason=None):
        self.status = status
        self.reason = reason

    @classmethod
    def pending(cls):
        return cls(FuelingStatus.PENDING)

    @classmethod
    def completed(cls, reason=None):
        return cls(FuelingStatus.COMPLETED, reason)

    @classmethod
    def cancelled(cls, reason=None):
        return cls(FuelingStatus.CANCELLED, reason)

    def can_transition_to(self, target):
        if target == FuelingStatus.COMPLETED:
            return self.status == FuelingStatus.PENDING
        if target == FuelingStatus.CANCELLED:
            return self.status == FuelingStatus.PENDING
        return False

    def transition_to(self, target, reason=None):
        if not self.can_transition_to(target):
            raise ValueError(
                f"Недопустимый переход из статуса {self.status} в {target}"
            )
        self.status = target
        self.reason = reason
        return self


class Fueling:
    def __init__(self, date, liters, price, mileage):
        self.date = date
        self.liters = liters
        self.price = price
        self.mileage = mileage
        self.state = FuelingState.pending()

    def complete(self, reason=None):
        return self.state.transition_to(
            FuelingStatus.COMPLETED, reason=reason
        )

    def cancel(self, reason=None):
        return self.state.transition_to(
            FuelingStatus.CANCELLED, reason=reason
        )

    def mark_completed(self, reason="Заправка успешно завершена"):
        return self.state.transition_to(
            FuelingStatus.COMPLETED, reason=reason
        )

    def mark_cancelled(self, reason="Заправка отменена"):
        return self.state.transition_to(
            FuelingStatus.CANCELLED, reason=reason
        )

    @property
    def is_completed(self):
        return self.state.status == FuelingStatus.COMPLETED

    @property
    def is_cancelled(self):
        return self.state.status == FuelingStatus.CANCELLED

    def __repr__(self):
        return (
            f"Fueling(date={self.date}, liters={self.liters}, "
            f"price={self.price}, mileage={self.mileage}, "
            f"status={self.state.status}, reason={self.state.reason})"
        )


if __name__ == "__main__":
    fueling = Fueling(
        date=datetime(2025, 1, 15),
        liters=40.0,
        price=55.0,
        mileage=12000,
    )
    print(f"До: {fueling}")

    fueling.mark_completed(reason="Оплата картой")
    print(f"После: {fueling}")

    try:
        fueling.mark_completed(reason="Повторный переход")
    except ValueError as error:
        print(f"Ошибка: {error}")

    cancelled = Fueling(
        date=datetime(2025, 1, 16),
        liters=30.0,
        price=54.0,
        mileage=12500,
    )
    cancelled.cancel(reason="Заправка не состоялась")
    print(f"Отменённая: {cancelled}")
