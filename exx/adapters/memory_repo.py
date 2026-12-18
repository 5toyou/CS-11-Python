class InMemoryLicenseRepository:
    def __init__(self) -> None:
        self._records: dict[str, str] = {}

    def get_by_id(self, license_id: str) -> str | None:
        return self._records.get(license_id)

    def save_raw(self, license_id: str, raw_record: str) -> None:
        self._records[license_id] = raw_record

    def list_ids(self) -> list[str]:
        return list(self._records.keys())
