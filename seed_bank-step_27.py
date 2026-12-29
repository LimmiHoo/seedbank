# === Stage 27: Настройки из окружения ===
# Project: SeedBank
import os
from datetime import datetime

PROJECT_PREFIX = "SEEDBANK_"

def _is_env_var_name(name: str) -> bool:
    return name.replace("_", "").isalnum() and name != ""

def load_project_settings() -> dict:
    prefix = PROJECT_PREFIX
    settings = {}
    for key, value in os.environ.items():
        if not key.startswith(prefix):
            continue
        setting_name = key[len(prefix):]
        if not _is_env_var_name(setting_name):
            continue
        if setting_name in ("DB_PATH", "SEEDS_FILE", "SOWS_FILE", "SETTINGS_FILE"):
            settings[setting_name] = value
        elif setting_name == "NOW":
            try:
                settings["NOW"] = datetime.fromisoformat(value)
            except ValueError:
                settings["NOW"] = datetime.now()
        elif setting_name == "DEFAULT_VIABILITY":
            try:
                settings["DEFAULT_VIABILITY"] = float(value)
            except ValueError:
                settings["DEFAULT_VIABILITY"] = 1.0
        elif setting_name == "DEFAULT_SOW_RATIO":
            try:
                settings["DEFAULT_SOW_RATIO"] = float(value)
            except ValueError:
                settings["DEFAULT_SOW_RATIO"] = 5.0
        else:
            settings[setting_name] = value
    return settings

def get_string_env(name: str, default: str = "") -> str:
    return os.environ.get(f"{PROJECT_PREFIX}{name}", default)

def get_int_env(name: str, default: int = 0) -> int:
    raw = os.environ.get(f"{PROJECT_PREFIX}{name}", "")
    try:
        return int(raw)
    except (ValueError, TypeError):
        return default

def get_float_env(name: str, default: float = 0.0) -> float:
    raw = os.environ.get(f"{PROJECT_PREFIX}{name}", "")
    try:
        return float(raw)
    except (ValueError, TypeError):
        return default

def get_bool_env(name: str, default: bool = False) -> bool:
    raw = os.environ.get(f"{PROJECT_PREFIX}{name}", "")
    return raw.strip().lower() in ("1", "true", "yes", "on")
