# === Stage 24: Сохранение в файл ===
# Project: SeedBank
import os
import json
import tempfile
from datetime import datetime


DEFAULT_FILE = "seedbank.json"


def load_state(path=DEFAULT_FILE):
    if not os.path.exists(path):
        return {"seeds": [], "sowing": []}
    try:
        with open(path, "r", encoding="utf-8") as f:
            return json.load(f)
    except (json.JSONDecodeError, OSError):
        return {"seeds": [], "sowing": []}


def save_state(state, path=DEFAULT_FILE):
    directory = os.path.dirname(os.path.abspath(path))
    fd, tmp_path = tempfile.mkstemp(dir=directory, prefix=".seedbank-", suffix=".tmp")
    try:
        with os.fdopen(fd, "w", encoding="utf-8") as f:
            json.dump(state, f, ensure_ascii=False, indent=2)
            f.flush()
            os.fsync(f.fileno())
        os.replace(tmp_path, path)
    except BaseException:
        if os.path.exists(tmp_path):
            os.remove(tmp_path)
        raise


if __name__ == "__main__":
    state = load_state()
    state["seeds"].append(
        {
            "name": "Полуночный вихрь",
            "culture": "томат",
            "amount": 12,
            "expiration": datetime(2026, 1, 1).isoformat(),
        }
    )
    save_state(state)
    print("Состояние сохранено в", DEFAULT_FILE)
