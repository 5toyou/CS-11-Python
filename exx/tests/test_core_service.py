from datetime import date
from adapters.memory_repo import InMemoryLicenseRepository
from domain.models import LicenseStatus
from domain.service import LicenseService


class FixedClock:
    def __init__(self, current_date: date) -> None:
        self._current_date = current_date

    def today(self) -> date:
        return self._current_date


def test_validate_active_expired_and_revoked_without_io() -> None:
    repo = InMemoryLicenseRepository()
    clock = FixedClock(date(2026, 6, 1))
    service = LicenseService(repository=repo, clock=clock)

    service.issue_license("LIC-1", "Clinic A", date(2026, 12, 31))
    service.issue_license("LIC-2", "Clinic B", date(2026, 1, 1))
    service.issue_license("LIC-3", "Clinic C", date(2026, 12, 31))
    service.revoke_license("LIC-3")

    assert service.validate_license("LIC-1").status == LicenseStatus.ACTIVE
    assert service.validate_license("LIC-2").status == LicenseStatus.EXPIRED
    assert service.validate_license("LIC-3").status == LicenseStatus.REVOKED
