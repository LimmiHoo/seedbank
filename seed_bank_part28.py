# === Stage 28: Журнал действий ===
# Project: SeedBank
import logging
from datetime import datetime


def configure_logger(name="seedbank", level=logging.INFO,
                     file_path="seedbank.log",
                     console=True, verbose=False):
    """
    Настройка журнала действий через стандартный модуль logging.

    Уровни: DEBUG (1), INFO (20), WARNING (30), ERROR (40), CRITICAL (50).
    При verbose=True уровень повышается до DEBUG для детального журнала.
    """
    logger = logging.getLogger(name)
    logger.setLevel(level)
    logger.handlers.clear()
    logger.propagate = False

    date_format = "%Y-%m-%d %H:%M:%S"

    if verbose:
        log_level = logging.DEBUG
    else:
        log_level = level

    stream_handler = logging.StreamHandler()
    stream_handler.setLevel(log_level)
    stream_format = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        date_format=date_format
    )
    stream_handler.setFormatter(stream_format)
    logger.addHandler(stream_handler)

    file_handler = logging.FileHandler(file_path, mode="a",
                                       encoding="utf-8")
    file_handler.setLevel(log_level)
    file_format = logging.Formatter(
        "%(asctime)s [%(levelname)s] %(name)s: %(message)s",
        date_format=date_format
    )
    file_handler.setFormatter(file_format)
    logger.addHandler(file_handler)

    return logger


def get_logger(name="seedbank"):
    """Получение или создание логгера по имени."""
    return logging.getLogger(name)


def log_action(logger, action, message, level=logging.INFO):
    """Запись действия в журнал с указанным уровнем."""
    getattr(logger, level).format(
        "%s: %s", action, message
    )


def log_event(logger, event, message, level=logging.INFO):
    """Запись события в журнал с указанием уровня."""
    getattr(logger, level).format(
        "%s: %s", event, message
    )


if __name__ == "__main__":
    logger = configure_logger(verbose=True)
    log_action(logger, "INFO", "Система SeedBank инициализирована")
    log_action(logger, "WARNING", "Низкий уровень логов, проверьте конфигурацию")
    log_action(logger, "ERROR", "Не удалось записать сорт: нехватка памяти")
    logger.debug("Отладочное сообщение для проверки уровня DEBUG")
    print("Журнал действий настроен и готов к работе")
