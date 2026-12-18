from datetime import date
from .models import License, LicenseStatus, ValidationResult
from .ports import Clock, LicenseRepository


class LicenseParser:

    def parse(self, raw: str) -> License:
        parts = [part.strip() for part in raw.split("|")]
        if len(parts) < 3:
            raise ValueError(f"Некоректний формат запису ліцензії: {raw!r}")

        license_id = parts[0]
        holder = parts[1]
        expires_on = date.fromisoformat(parts[2])
        revoked = len(parts) >= 4 and parts[3].lower() == "revoked"

        return License(
            license_id=license_id,
            holder=holder,
            expires_on=expires_on,
            revoked=revoked,
        )


class LicenseService:

    def __init__(
        self,
        repository: LicenseRepository,
        clock: Clock,
        parser: LicenseParser | None = None,
    ) -> None:
        self._repository = repository
        self._clock = clock
        self._parser = parser or LicenseParser()

    def issue_license(
        self,
        license_id: str,
        holder: str,
        expires_on: date,
    ) -> ValidationResult:
        if not license_id.strip() or not holder.strip():
            raise ValueError("ID ліцензії та власник не можуть бути порожніми.")

        raw_record = f"{license_id.strip()}|{holder.strip()}|{expires_on.isoformat()}|active"
        self._repository.save_raw(license_id.strip(), raw_record)
        return ValidationResult(
            license_id=license_id.strip(),
            status=LicenseStatus.ACTIVE,
            message="Ліцензію видано.",
        )

    def validate_license(self, license_id: str) -> ValidationResult:
        raw = self._repository.get_by_id(license_id.strip())
        if raw is None:
            return ValidationResult(
                license_id=license_id,
                status=LicenseStatus.REVOKED,
                message="Ліцензію не знайдено.",
            )

        license_obj = self._parser.parse(raw)
        status = license_obj.evaluate_status(self._clock.today())
        messages = {
            LicenseStatus.ACTIVE: f"Дійсна для {license_obj.holder} до {license_obj.expires_on}.",
            LicenseStatus.EXPIRED: f"Термін дії минув {license_obj.expires_on}.",
            LicenseStatus.REVOKED: f"Ліцензію відкликано ({license_obj.holder}).",
        }
        return ValidationResult(
            license_id=license_obj.license_id,
            status=status,
            message=messages[status],
        )

    def revoke_license(self, license_id: str) -> ValidationResult:
        raw = self._repository.get_by_id(license_id.strip())
        if raw is None:
            return ValidationResult(
                license_id=license_id,
                status=LicenseStatus.REVOKED,
                message="Ліцензію не знайдено для відкликання.",
            )

        license_obj = self._parser.parse(raw)
        updated_raw = (
            f"{license_obj.license_id}|{license_obj.holder}|"
            f"{license_obj.expires_on.isoformat()}|revoked"
        )
        self._repository.save_raw(license_obj.license_id, updated_raw)
        return ValidationResult(
            license_id=license_obj.license_id,
            status=LicenseStatus.REVOKED,
            message="Ліцензію відкликано.",
        )
