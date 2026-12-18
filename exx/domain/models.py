from dataclasses import dataclass
from datetime import date
from enum import Enum


class LicenseStatus(str, Enum):
    ACTIVE = "active"
    EXPIRED = "expired"
    REVOKED = "revoked"


@dataclass(frozen=True)
class License:
    license_id: str
    holder: str
    expires_on: date
    revoked: bool = False

    def evaluate_status(self, today: date) -> LicenseStatus:
        if self.revoked:
            return LicenseStatus.REVOKED
        if self.expires_on < today:
            return LicenseStatus.EXPIRED
        return LicenseStatus.ACTIVE


@dataclass(frozen=True)
class ValidationResult:
    license_id: str
    status: LicenseStatus
    message: str
