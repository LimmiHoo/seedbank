# === Stage 18: Активность по дням недели ===
# Project: SeedBank
import collections
from datetime import datetime

DAYS = ["Пн", "Вт", "Ср", "Чт", "Пт", "Сб", "Вс"]


def build_activity_map(seeds):
    """Считаем по каждому посеву, в какие дни недели он был активен."""
    activity = collections.defaultdict(list)
    for seed in seeds:
        if not seed.get("sown_dates"):
            continue
        for day in seed["sown_dates"]:
            activity[day.weekday()].append(seed["name"])
    return activity


def format_activity_map(activity, current=None):
    """Формируем текстовую карту активности по дням недели."""
    lines = []
    for idx, day_name in enumerate(DAYS):
        entries = activity.get(idx, [])
        if entries:
            lines.append(f"{day_name}: {', '.join(entries)}")
        else:
            lines.append(f"{day_name}:")
    return "\n".join(lines)


def print_activity_map(seeds, current=None):
    """Выводим карту активности по дням недели."""
    activity = build_activity_map(seeds)
    if current:
        print(f"Активность по дням недели (на {current.strftime('%d.%m.%Y')})")
        print(format_activity_map(activity, current))
    else:
        print(format_activity_map(activity))


if __name__ == "__main__":
    sample = [
        {"name": "Томат «Бычье сердце»", "sown_dates": [datetime(2024, 3, 15)]},
        {"name": "Морковь «Нантская»", "sown_dates": [datetime(2024, 3, 16)]},
        {"name": "Укроп «Аroma»", "sown_dates": [datetime(2024, 3, 17)]},
    ]
    print_activity_map(sample, current=datetime(2024, 3, 18))
