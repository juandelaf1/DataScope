"""Small connector interface that cannot bypass the source permission gate."""
from __future__ import annotations

import time
from abc import ABC, abstractmethod
from dataclasses import dataclass, field
from datetime import UTC, datetime
from enum import StrEnum
from typing import Callable

from .permissions import Permission, PermissionDenied, PermissionGate
from .privacy import minimize_record, sanitize_error


class AccessStrategy(StrEnum):
    """Access methods in priority order; scraping is last and needs authorization."""

    OFFICIAL_API = "official_api"
    OFFICIAL_DOWNLOAD = "official_dataset_download"
    AUTHORIZED_PROVIDER = "authorized_provider"
    DOCUMENTED_REPORT = "documented_report"
    AUTHORIZED_SCRAPING = "authorized_scraping"


class ConnectorError(RuntimeError):
    """A connector failed without exposing sensitive response content."""


class ConnectorValidationError(ConnectorError):
    """A fetched record does not satisfy the connector contract."""


@dataclass(frozen=True)
class ConnectorResult:
    source_id: str
    records: list[dict]
    provenance: dict
    request_count: int
    warnings: list[str] = field(default_factory=list)


class BaseConnector(ABC):
    """Template for permission-gated connectors.

    Subclasses implement ``_fetch`` (network/read) and may override
    ``normalize``. The public ``run`` method always checks access, collection and
    processing permissions before returning records.
    """

    source_id: str = ""
    connector_version: str = "0.1.0"
    access_strategy: AccessStrategy = AccessStrategy.OFFICIAL_API
    schema_version: str = "salary-observation-v1"
    methodology_version: str = "p0.3"
    source_reference: str = ""
    required_fields: tuple[str, ...] = ("role_normalized", "salary_eur")
    min_interval_seconds: float = 0.0

    def __init__(
        self,
        gate: PermissionGate | None = None,
        *,
        lineage_run: object | None = None,
        max_retries: int = 1,
        sleep: Callable[[float], None] = time.sleep,
        clock: Callable[[], float] = time.monotonic,
        min_interval_seconds: float | None = None,
    ):
        if not self.source_id:
            raise ConnectorError("connector must declare a source_id")
        if max_retries < 0:
            raise ValueError("max_retries must be non-negative")
        if min_interval_seconds is not None:
            self.min_interval_seconds = min_interval_seconds
        self.gate = gate or PermissionGate()
        self.lineage_run = lineage_run
        self.max_retries = max_retries
        self._sleep = sleep
        self._clock = clock
        self._last_fetch_at: float | None = None
        self.fetch_calls = 0
        self.last_error: str | None = None

    def _check(self, permission: Permission) -> None:
        decision = self.gate.require(self.source_id, permission)
        if self.lineage_run is not None and hasattr(self.lineage_run, "record_permission"):
            self.lineage_run.record_permission(decision)

    def _wait_for_rate_limit(self) -> None:
        if self.min_interval_seconds <= 0:
            return
        now = self._clock()
        if self._last_fetch_at is not None:
            delay = self.min_interval_seconds - (now - self._last_fetch_at)
            if delay > 0:
                self._sleep(delay)
                now = self._clock()
        self._last_fetch_at = now

    @abstractmethod
    def _fetch(self) -> list[dict]:
        """Return raw records. Called only after access/collection checks."""

    def normalize(self, record: dict) -> dict:
        return minimize_record(record)

    def validate(self, record: dict) -> None:
        missing = [field_name for field_name in self.required_fields if field_name not in record]
        if missing:
            raise ConnectorValidationError(
                "record is missing required fields: " + ", ".join(missing)
            )

    def _fetch_with_retries(self) -> list[dict]:
        for attempt in range(self.max_retries + 1):
            try:
                self._wait_for_rate_limit()
                self.fetch_calls += 1
                return self._fetch()
            except PermissionDenied:
                raise
            except Exception as exc:  # noqa: BLE001 - converted to sanitized error
                self.last_error = sanitize_error(exc)
                if attempt >= self.max_retries:
                    raise ConnectorError(self.last_error) from exc
        raise ConnectorError("connector retry loop exhausted")

    def run(self) -> ConnectorResult:
        self._check(Permission.ACCESS)
        self._check(Permission.COLLECTION)
        raw_records = self._fetch_with_retries()
        self._check(Permission.PROCESSING)

        records: list[dict] = []
        for record in raw_records:
            self.validate(record)
            records.append(self.normalize(record))

        provenance = {
            "source_id": self.source_id,
            "connector_version": self.connector_version,
            "schema_version": self.schema_version,
            "methodology_version": self.methodology_version,
            "source_reference": self.source_reference,
            "access_strategy": self.access_strategy.value,
            "fetched_at_utc": datetime.now(UTC).replace(microsecond=0).isoformat(),
            "request_count": self.fetch_calls,
            "records_received": len(raw_records),
            "records_accepted": len(records),
        }
        return ConnectorResult(
            source_id=self.source_id,
            records=records,
            provenance=provenance,
            request_count=self.fetch_calls,
        )


class FixtureConnector(BaseConnector):
    """Offline connector used by tests and examples; never performs network I/O."""

    connector_version = "fixture-0.1.0"

    def __init__(
        self,
        source_id: str,
        records: list[dict],
        gate: PermissionGate | None = None,
        *,
        fail_times: int = 0,
        **kwargs,
    ):
        self.source_id = source_id
        self._records = [dict(record) for record in records]
        self._fail_times = fail_times
        super().__init__(gate, **kwargs)

    def _fetch(self) -> list[dict]:
        if self.fetch_calls <= self._fail_times:
            raise RuntimeError("temporary fixture failure token=super-secret")
        return [dict(record) for record in self._records]
