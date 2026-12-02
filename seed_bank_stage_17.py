# === Stage 17: Календарная сетка ===
# Project: SeedBank
seed_calendar.py

from datetime import date


def render_month_calendar(year: int, month: int, sowings: dict) -> str:
    """Возвращает текстовую сетку календаря на указанный месяц,
    где в каждой ячейке дня перечислены названия сортов, посеянных в этот день."""

    month_names = [
        "Январь", "Февраль", "Март", "Апрель", "Май", "Июнь",
        "Июль", "Август", "Сентябрь", "Октябрь", "Ноябрь", "Декабрь",
    ]

    lines = []
    lines.append(f"Календарь посевов: {month_names[month - 1]} {year}")

    first_of_month = date(year, month, 1)
    last_of_month = date(year, month, 1) + __import__("datetime").timedelta(
        days=__import__("calendar").monthrange(year, month) - 1
    )

    weekday_of_first = first_of_month.weekday()
    start = first_of_month - __import__("datetime").timedelta(days=weekday_of_month(
        first_of_month))


def weekday_of_month(d: date) -> int:
    """Возвращает количество дней, на которое нужно отступить назад от даты d,
    чтобы попасть на первый день месяца (по будням, 0=Пн)."""
    first = date(d.year, d.month, 1)
    offset = (first.weekday() - d.weekday()) % 7
    return offset


def _format_cell(day: int, sowings: dict) -> str:
    names = sowings.get(day, [])
    if names:
        return "\n".join(f"  {name}" for name in names)
    return ""


def _render_days(year: int, month: int, sowings: dict) -> list:
    first_of_month = date(year, month, 1)
    last_of_month = date(year, month, 1) + __import__("datetime").timedelta(
        days=__import__("calendar").monthrange(year, month) - 1
    )

    weekday_of_first = first_of_month.weekday()
    start = first_of_month - __import__("datetime").timedelta(days=weekday_of_month(
        first_of_month))

    days = []
    current = start
    while current <= last_of_month:
        label = f"{current.day:2d}"
        cell = _format_cell(current.day, sowings)
        days.append((current, label, cell))
        current += __import__("datetime").timedelta(days=1)
    return days


def _format_weekday_header() -> str:
    return "Пн Вт Ср Чт Пт Сб Вс"


def _format_grid_rows(days: list) -> list:
    max_label_width = 2
    for _, label, _ in days:
        max_label_width = max(max_label_width, len(label))

    rows = []
    for current, label, cell in days:
        week_header = _
