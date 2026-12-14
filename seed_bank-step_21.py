# === Stage 21: Экспорт в JSON ===
# Project: SeedBank
import json
from datetime import date


class Variety:
    def __init__(self, name, culture, quantity, expiry):
        self.name = name
        self.culture = culture
        self.quantity = quantity
        self.expiry = expiry

    def to_dict(self):
        return {
            "name": self.name,
            "culture": self.culture,
            "quantity": self.quantity,
            "expiry": self.expiry.isoformat() if isinstance(self.expiry, date) else self.expiry,
        }


class Sowing:
    def __init__(self, date, variety_name, expected_viability):
        self.date = date
        self.variety_name = variety_name
        self.expected_viability = expected_viability

    def to_dict(self):
        return {
            "date": self.date.isoformat() if isinstance(self.date, date) else self.date,
            "variety_name": self.variety_name,
            "expected_viability": self.expected_viability,
        }


def export_to_json(varieties, sowings):
    data = {
        "varieties": [v.to_dict() for v in varieties],
        "sowings": [s.to_dict() for s in sowings],
    }
    return json.dumps(data, indent=2, sort_keys=True, ensure_ascii=False)


if __name__ == "__main__":
    sample_varieties = [
        Variety("Маша", "Томат", 24, date(2025, 6, 1)),
        Variety("Абаканский розовый", "Томат", 18, date(2025, 5, 20)),
    ]
    sample_sowings = [
        Sowing(date(2025, 3, 15), "Маша", 90),
        Sowing(date(2025, 3, 15), "Абаканский розовый", 85),
    ]
    print(export_to_json(sample_varieties, sample_sowings))
