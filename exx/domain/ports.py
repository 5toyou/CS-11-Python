from datetime import date
from typing import Protocol


class LicenseRepository(Protocol):
    def get_by_id(self, license_id: str) -> str | None:
        ...

    def save_raw(self, license_id: str, raw_record: str) -> None:
        ...

    def list_ids(self) -> list[str]:
        ...


class Clock(Protocol):
    def today(self) -> date:
        ...
