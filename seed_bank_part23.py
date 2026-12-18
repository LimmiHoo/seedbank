# === Stage 23: Импорт из CSV ===
# Project: SeedBank
"""Модуль SeedBank: импорт сортов из CSV-строки.

Сопоставляет заголовки колонок и пропускает пустые строки.
Работает с разделителями ; и табуляцией, а также со стандартными запятыми.
"""

import csv
import io
import re
from datetime import date


class SeedSort:
    """Сорт: название, культура, количество и срок годности."""

    def __init__(self, name, culture, quantity, expiry):
        self.name = name
        self.culture = culture
        self.quantity = quantity
        self.expiry = expiry

    def to_row(self, delimiter=","):
        return [
            self.name,
            self.culture,
            str(self.quantity),
            self.expiry.isoformat() if self.expiry else "",
        ]

    def __repr__(self):
        return f"SeedSort({self.name!r}, {self.culture!r}, {self.quantity!r}, {self.expiry!r})"


FIELDNAMES = ["name", "culture", "quantity", "expiry"]

KEY_MAP = {
    "название": "name",
    "назв": "name",
    "sort": "name",
    "name": "name",
    "культура": "culture",
    "культуры": "culture",
    "crop": "culture",
    "количество": "quantity",
    "кол-во": "quantity",
    "qty": "quantity",
    "срок годности": "expiry",
    "годность": "expiry",
    "expiry": "expiry",
}


def _normalize_key(header):
    text = re.sub(r"\s+", " ", header.strip()).lower()
    for pattern, key in KEY_MAP.items():
        if pattern and pattern in text:
            return key
    return None


def _clean_header(header):
    return header.strip().strip('"').strip()


def _parse_expiry(value):
    if not value:
        return None
    text = value.strip().strip('"').strip()
    for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y", "%Y.%m.%d"):
        try:
            return date.fromisoformat(text)
        except ValueError:
            pass
    for fmt in ("%d.%m.%Y", "%d/%m/%Y", "%Y.%m.%d"):
        try:
            return date.fromformat(text, fmt)
        except (ValueError, TypeError):
            pass
    return None


def parse_csv_line(csv_text, delimiter=","):
    """Разбор CSV-строки в список SeedSort.

    Пустые строки и строки без данных пропускаются.
    """
    if not csv_text or not csv_text.strip():
        return []

    reader = csv.reader(io.StringIO(csv_text), delimiter=delimiter)
    rows = list(reader)
    if not rows:
        return []

    headers = [
        _clean_header(col) for col in rows[0]
    ]
    index = {key: idx for idx, key in enumerate(headers)}
    missing = [name for name in FIELDNAMES if name not in index]
    if missing:
        raise ValueError(
            f"CSV не содержит обязательные колонки: {', '.join(missing)}"
        )

    def col(name):
        return rows[1][index[name]]

    sorts = []
    for raw in rows[1:]:
        if not raw or all(cell.strip() == "" for cell in raw):
            continue
        length = len(raw)
        if length < len(FIELDNAMES):
            raise ValueError("Строка CSV короче ожидаемого количества полей")

        name = col("name").strip()
        if not name:
            continue
        culture = col("culture").strip()
        quantity = _int_or_none(col("quantity"))
        expiry = _parse_expiry(col("expiry"))
        sorts.append(SeedSort(name, culture, quantity, expiry))
    return sorts


def _int_or_none(text):
    if not text:
        return None
    text = text.strip().strip('"').strip()
    try:
        return int(text)
    except ValueError:
        try:
            return float(text)
        except ValueError:
            return None


if __name__ == "__main__":
    sample = (
        "Название;Культура;Количество;Срок годности\n"
        "Морковь Дедка;Овощная;500;2026-03-15\n"
        "\n"
        "   \n"
        "Помидор Бычье сердце;Овощная;1000;31.12.2025\n"
    )
    for sort in parse_csv_line(sample, delimiter=";"):
        print(sort)
