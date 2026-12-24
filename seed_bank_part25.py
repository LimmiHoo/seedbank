# === Stage 25: Миграции схемы ===
# Project: SeedBank
from datetime import date


class MigrationError(Exception):
    pass


class MigrationRegistry:
    def __init__(self):
        self._migrations = {}

    def register(self, version, func):
        if version in self._migrations:
            raise MigrationError(
                f"Миграция для версии {version} уже зарегистрирована"
            )
        self._migrations[version] = func

    def __getitem__(self, version):
        return self._migrations[version]

    def __contains__(self, version):
        return version in self._migrations

    def versions(self):
        return sorted(self._migrations)


def _apply_migration(schema, migration, from_version, to_version):
    if from_version not in migration:
        raise MigrationError(
            f"Неизвестная версия схемы {from_version} при миграции "
            f"в {to_version}"
        )
    migration[from_version](schema)
    return to_version


def migrate_schema(schema, registry, from_version, to_version):
    if from_version == to_version:
        return from_version

    if to_version < from_version:
        raise MigrationError(
            f"Нельзя откатить схему с {from_version} до {to_version}"
        )

    current = from_version
    while current < to_version:
        next_version = current + 1
        if next_version not in registry:
            raise MigrationError(
                f"Пропущена версия миграции {next_version} при миграции "
                f"с {from_version} до {to_version}"
            )
        current = _apply_migration(
            schema, registry, current, registry[next_version]
        )
    return current


class Schema:
    def __init__(self):
        self.columns = []
        self.rows = []


def m01_add_seed_name(schema):
    schema.columns.append("name")


def m02_add_crop(schema):
    schema.columns.append("crop")


def m03_add_quantity(schema):
    schema.columns.append("quantity")


def m04_add_expiry(schema):
    schema.columns.append("expiry_date")


def m05_seed_expiry_to_date(schema):
    schema.columns.append("germination_date")


def m06_add_sowing(schema):
    schema.columns.append("sowing_date")
    schema.columns.append("sprout_rate")


def build_registry():
    registry = MigrationRegistry()
    registry.register(1, m01_add_seed_name)
    registry.register(2, m02_add_crop)
    registry.register(3, m03_add_quantity)
    registry.register(4, m04_add_expiry)
    registry.register(5, m05_seed_expiry_to_date)
    registry.register(6, m06_add_sowing)
    return registry


if __name__ == "__main__":
    registry = build_registry()
    schema = Schema()
    migrate_schema(schema, registry, 1, 6)
    print(schema.columns)
