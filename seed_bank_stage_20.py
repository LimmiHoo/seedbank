# === Stage 20: Рекомендации ===
# Project: SeedBank
from __future__ import annotations


def _days_until(expiry: str, today: str) -> int:
    from datetime import date

    today = date.fromisoformat(today)
    expiry = date.fromisoformat(expiry)
    return (expiry - today).days


def _priority_for_seed(seed: dict, today: str) -> tuple:
    days_left = _days_until(seed["expiry"], today)
    if days_left <= 0:
        return "просрочен", 100
    if days_left <= 7:
        return "срочно", 80
    return "в порядке", 10


def _priority_for_sowing(seed: dict, today: str) -> tuple:
    days_left = _days_until(seed["expiry"], today)
    if days_left <= 0:
        return "просрочен", 100
    if days_left <= 14:
        return "посеять скорее", 70
    return "можно отложить", 20


def _best_action_from_seeds(seeds: list[dict], today: str) -> dict | None:
    scored = []
    for seed in seeds:
        prio, weight = _priority_for_seed(seed, today)
        scored.append((prio, weight, seed))
    if not scored:
        return None
    scored.sort(key=lambda item: item[0], reverse=True)
    _, _, urgent = scored[0]
    return {
        "type": "сорт",
        "name": urgent["name"],
        "culture": urgent.get("culture"),
        "days_left": _days_until(urgent["expiry"], today),
        "priority": urgent["priority"],
    }


def _best_action_from_sowings(sowings: list[dict], today: str) -> dict | None:
    scored = []
    for sowing in sowings:
        days_left = _days_until(sowing["expiry"], today)
        if days_left <= 0:
            prio = "просрочен"
            weight = 100
        elif days_left <= 7:
            prio = "срочно"
            weight = 80
        else:
            prio = "в порядке"
            weight = 10
        scored.append((prio, weight, sowing))
    if not scored:
        return None
    scored.sort(key=lambda item: item[0], reverse=True)
    _, _, urgent = scored[0]
    return {
        "type": "посев",
        "name": urgent["name"],
        "culture": urgent.get("culture"),
        "days_left": _days_until(urgent["expiry"], today),
        "priority": urgent["priority"],
    }


def next_action(seeds: list[dict], sowings: list[dict], today: str) -> dict | None:
    seed_action = _best_action_from_seeds(seeds, today)
    sowing_action = _best_action_from_sowings(sowings, today)
    if not seed_action and not sowing_action:
        return None
    if not seed_action:
        return sowing_action
    if not sowing_action:
        return seed_action
    if seed_action["priority"] > sowing_action["priority"]:
        return seed_action
    return sowing_action


def next_actions(seeds: list[dict], sowings: list[dict], today: str) -> list[dict]:
    result = []
    for source in (seeds, sowings):
        action = _best_action_from(source, today)
        if action:
            result.append(action)
    result.sort(key=lambda item: item["priority"], reverse=True)
    return result


def _priority_for(source: list[dict], today: str) -> dict | None:
    scored = []
    for item in source:
        days_left = _days_until(item["expiry"], today)
        if days_left <= 0:
            prio = "просрочен"
            weight = 100
        elif days_left <= 7:
            prio = "срочно"
            weight = 80
        else:
            prio = "в порядке"
            weight = 10
        scored.append((prio, weight, item))
    if not scored:
        return None
    scored.sort(key=lambda item: item[0], reverse=True)
    _, _, urgent = scored[0]
    return {
        "type": "сорт" if source == "seeds" else "посев",
        "name": urgent["name"],
        "culture": urgent.get("culture"),
        "days_left": _days_until(urgent["expiry"], today),
        "priority": urgent["priority"],
    }
