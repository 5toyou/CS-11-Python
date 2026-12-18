from pathlib import Path


class TextFileLicenseRepository:

    def __init__(self, file_path: Path) -> None:
        self._file_path = file_path
        self._file_path.parent.mkdir(parents=True, exist_ok=True)
        if not self._file_path.exists():
            self._file_path.write_text("", encoding="utf-8")

    def _read_all(self) -> dict[str, str]:
        records: dict[str, str] = {}
        for line in self._file_path.read_text(encoding="utf-8").splitlines():
            stripped = line.strip()
            if not stripped or stripped.startswith("#"):
                continue
            license_id = stripped.split("|", 1)[0].strip()
            records[license_id] = stripped
        return records

    def get_by_id(self, license_id: str) -> str | None:
        return self._read_all().get(license_id)

    def save_raw(self, license_id: str, raw_record: str) -> None:
        records = self._read_all()
        records[license_id] = raw_record
        content = "\n".join(records.values()) + ("\n" if records else "")
        self._file_path.write_text(content, encoding="utf-8")

    def list_ids(self) -> list[str]:
        return list(self._read_all().keys())
