# === Stage 19: Всхожесть ===
# Project: SeedBank
import datetime


def parse_date(value):
    if isinstance(value, datetime.datetime):
        return value.date()
    if isinstance(value, str):
        return datetime.date.fromisoformat(value.strip())
    raise ValueError(f"Невозможно распознать дату: {value!r}")


def calculate_germination_rate(plantings):
    total_seeds = 0
    sprouted = 0
    for planting in plantings:
        if not isinstance(planting, dict):
            raise TypeError("Посев должен быть словарём")
        sown = int(planting["sown"])
        sprouted_count = int(planting["sprouted"])
        total_seeds += sown
        sprouted += sprouted_count
    if total_seeds == 0:
        return 0.0
    return round(sprouted / total_seeds * 100, 2)


def calculate_germination_rate_by_culture(plantings):
    groups = {}
    for planting in plantings:
        culture = planting.get("culture", "без культуры")
        groups.setdefault(culture, []).append(planting)
    return {
        culture: calculate_germination_rate(group)
        for culture, group in groups.items()
    }


def format_germination_report(plantings):
    rate = calculate_germination_rate(plantings)
    return f"Всхожесть: {rate}% ({sum(p['sprouted'] for p in plantings)}/{sum(p['sown'] for p in plantings)})"
