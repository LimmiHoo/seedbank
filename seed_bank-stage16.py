# === Stage 16: Сравнение периодов ===
# Project: SeedBank
from datetime import date, timedelta


class Period:
    def __init__(self, start, duration):
        self.start = start
        self.duration = duration

    @property
    def end(self):
        return self.start + self.duration

    def is_within(self, other):
        return self.start >= other.start and self.end <= other.end

    def overlaps(self, other):
        return self.start <= other.end and self.end >= other.start


def compare_periods(period_a, period_b):
    if period_a.is_within(period_b):
        return "period_a inside period_b"
    if period_b.is_within(period_a):
        return "period_b inside period_a"
    if period_a.overlaps(period_b):
        return "period_a overlaps period_b"
    if period_a.end < period_b.start:
        return "period_a before period_b"
    return "period_a after period_b"


def compare_shelf_life(shelf_life_a, shelf_life_b):
    if shelf_life_a == shelf_life_b:
        return "equal"
    if shelf_life_a > shelf_life_b:
        return "shelf_life_a longer"
    return "shelf_life_b longer"


if __name__ == "__main__":
    seed_a = Period(date(2024, 1, 1), timedelta(days=90))
    seed_b = Period(date(2024, 1, 15), timedelta(days=45))
    print(compare_periods(seed_a, seed_b))
    print(compare_shelf_life(timedelta(days=180), timedelta(days=90)))
