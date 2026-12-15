"""Manual, permission-gated ingestion runner.

There are deliberately no real connectors registered here. The runner is a
scaffold for authorized sources and defaults to a dry run; it never commits,
publishes or downloads on its own.
"""
from __future__ import annotations

from dataclasses import dataclass, field

from .connectors import BaseConnector, ConnectorError
from .permissions import Permission, PermissionDenied, PermissionGate, RegistryError
from .privacy import sanitize_error


@dataclass
class IngestionReport:
    status: str
    dry_run: bool
    authorized_sources: list[str] = field(default_factory=list)
    planned_sources: list[str] = field(default_factory=list)
    executed_sources: list[str] = field(default_factory=list)
    skipped: list[dict] = field(default_factory=list)

    def to_dict(self) -> dict:
        return {
            "status": self.status,
            "dry_run": self.dry_run,
            "authorized_sources": self.authorized_sources,
            "planned_sources": self.planned_sources,
            "executed_sources": self.executed_sources,
            "skipped": self.skipped,
        }


class IngestionRunner:
    """Run only connectors whose sources explicitly authorize the operations."""

    def __init__(
        self,
        connectors: dict[str, BaseConnector] | None = None,
        *,
        gate: PermissionGate | None = None,
        dry_run: bool = True,
    ):
        self.connectors = connectors or {}
        self.gate = gate or PermissionGate()
        self.dry_run = dry_run

    def run(self, source_ids: list[str] | None = None) -> IngestionReport:
        report = IngestionReport(
            status="no_connectors" if not self.connectors else "no_authorized_sources",
            dry_run=self.dry_run,
        )
        if not self.connectors:
            return report
        selected = source_ids if source_ids is not None else list(self.connectors)
        try:
            for source_id in selected:
                connector = self.connectors.get(source_id)
                if connector is None:
                    report.skipped.append(
                        {"source_id": source_id, "reason": "no connector registered"}
                    )
                    continue
                access = self.gate.check(source_id, Permission.ACCESS)
                collection = self.gate.check(source_id, Permission.COLLECTION)
                if not access.allowed or not collection.allowed:
                    report.skipped.append(
                        {
                            "source_id": source_id,
                            "reason": access.reason
                            if not access.allowed
                            else collection.reason,
                        }
                    )
                    continue
                report.authorized_sources.append(source_id)
                if self.dry_run:
                    report.planned_sources.append(source_id)
                    continue
                try:
                    connector.run()
                except PermissionDenied as exc:
                    report.skipped.append(
                        {"source_id": source_id, "reason": sanitize_error(exc)}
                    )
                    continue
                except ConnectorError as exc:
                    report.skipped.append(
                        {"source_id": source_id, "reason": sanitize_error(exc)}
                    )
                    continue
                report.executed_sources.append(source_id)
        except RegistryError as exc:
            report.status = "configuration_error"
            report.skipped.append({"source_id": "*", "reason": sanitize_error(exc)})
            return report

        if report.status == "configuration_error":
            return report
        if not report.authorized_sources:
            report.status = "no_authorized_sources"
        elif self.dry_run:
            report.status = "dry_run"
        elif report.skipped:
            report.status = "completed_with_skips"
        else:
            report.status = "completed"
        return report
