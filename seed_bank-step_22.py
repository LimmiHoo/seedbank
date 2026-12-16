# === Stage 22: Импорт из JSON ===
# Project: SeedBank
from datetime import datetime

class SeedBankImportError(Exception):
    pass

class SeedImportResult:
    def __init__(self, accepted, rejected):
        self.accepted = accepted
        self.rejected = rejected

    @property
    def count(self):
        return len(self.accepted) + len(self.rejected)

    def report(self):
        lines = ["Импорт JSON: {} записей обработано".format(self.count)]
        lines.append("Принято: {}".format(len(self.accepted)))
        lines.append("Отклонено: {}".format(len(self.rejected)))
        for record in self.rejected:
            lines.append("  - {}".format(record))
        return "\n".join(lines)


def _parse_date(value):
    if isinstance(value, str):
        for fmt in ("%Y-%m-%d", "%d.%m.%Y", "%d/%m/%Y"):
            try:
                return datetime.strptime(value, fmt).date()
            except ValueError:
                continue
    return None


def _validate_seed(entry):
    errors = []
    if not isinstance(entry, dict):
        return ["запись не является объектом"]

    name = entry.get("название")
    if not name or not isinstance(name, str):
        errors.append("отсутствует или некорректно название")

    culture = entry.get("культура")
    if not culture or not isinstance(culture, str):
        errors.append("отсутствует или некорректна культура")

    quantity = entry.get("количество")
    if not isinstance(quantity, (int, float)) or quantity <= 0:
        errors.append("некорректное количество")

    shelf = _parse_date(entry.get("срок годности"))
    if shelf is None:
        errors.append("некорректный срок годности")

    return errors


def import_seeds_from_json(text):
    try:
        data = eval(text, {"__builtins__": {}}, {})
    except Exception as exc:
        raise SeedBankImportError("синтаксическая ошибка: {}".format(exc))

    if not isinstance(data, list):
        raise SeedBankImportError("корневой элемент должен быть списком")

    accepted = []
    rejected = []
    for index, entry in enumerate(data):
        errors = _validate_seed(entry)
        if errors:
            rejected.append("запись #{}: {}".format(index + 1, "; ".join(errors)))
        else:
            accepted.append(entry)

    return SeedImportResult(accepted, rejected)
