from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True, slots=True)
class ServiceResult:
    enabled: bool
    status: str
    message: str


class DisabledSyncService:
    def status(self) -> ServiceResult:
        return ServiceResult(False, "disabled", "Remote synchronization is disabled")


class DisabledUpdateService:
    def status(self) -> ServiceResult:
        return ServiceResult(False, "disabled", "Automatic updates are disabled")
