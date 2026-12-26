# === Stage 26: Табличный вывод ===
# Project: SeedBank
from datetime import date


def truncate(value: str, width: int) -> str:
    if value is None:
        return ""
    value = str(value)
    if len(value) <= width:
        return value
    return value[: width - 3] + "\u2026"


def format_table(headers, rows, column_widths=None) -> str:
    if column_widths is None:
        column_widths = [
            max(len(header), *(len(row) for row in rows)) for header, row in zip(headers, rows)
        ]

    separator = "+" + "+".join("-" * width for width in column_widths) + "+"
    lines = [separator]

    def render(cells):
        return "|" + "|".join(
            truncate(str(cell), width).ljust(width) for cell, width in zip(cells, column_widths)
        ) + "|"

    lines.append(render(headers))
    lines.append(separator)

    for row in rows:
        lines.append(render(row))

    lines.append(separator)
    return "\n".join(lines)


def print_inventory_table(inventory) -> None:
    headers = ["Название", "Культура", "Кол-во", "Годен до", "Всхожесть"]
    rows = [
        [
            item.name,
            item.culture,
            item.quantity,
            item.expiry_date.strftime("%d.%m.%Y") if item.expiry_date else "-",
            item.viability,
        ]
        for item in inventory
    ]
    print(format_table(headers, rows, [20, 12, 8, 12, 8]))


class Seed:
    def __init__(self, name, culture, quantity, expiry_date, viability):
        self.name = name
        self.culture = culture
        self.quantity = quantity
        self.expiry_date = expiry_date
        self.viability = viability


class Sowing:
    def __init__(self, seed, date_planted):
        self.seed = seed
        self.date_planted = date_planted


if __name__ == "__main__":
    seed1 = Seed("Розмарин", "Травы", 30, date(2025, 12, 1), "85%")
    seed2 = Seed("Томат 'Бычье сердце'", "Овощи", 120, date(2025, 6, 15), "90%")
    seed3 = Seed("Укроп", "Зелень", 500, date(2025, 3, 1), "70%")

    inventory = [seed1, seed2, seed3]
    print_inventory_table(inventory)
