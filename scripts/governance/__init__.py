"""Source governance primitives for DataScope.

The package is deliberately small: a permission gate, connector template,
privacy controls, lineage records, an optional ingestion runner and a legacy-path
guard. It does not grant any source rights by itself.
"""

from .connectors import (
    AccessStrategy,
    BaseConnector,
    ConnectorError,
    ConnectorResult,
    ConnectorValidationError,
    FixtureConnector,
)
from .ingestion import IngestionReport, IngestionRunner
from .lineage import (
    IngestionRun,
    LineageError,
    RunRecord,
    quarantine_invalid,
    validate_contract,
)
from .permissions import (
    AccessDecision,
    Permission,
    PermissionDenied,
    PermissionGate,
    RegistryError,
    SourcePolicy,
    load_registry,
)
from .privacy import (
    AggregationPolicy,
    PrivacyError,
    assert_aggregate_export,
    detect_pii,
    generalize_country,
    generalize_role,
    generalize_seniority,
    minimize_record,
    safe_aggregate,
    sanitize_error,
    sanitize_text,
)

__all__ = [
    "AccessDecision",
    "AccessStrategy",
    "AggregationPolicy",
    "BaseConnector",
    "ConnectorError",
    "ConnectorResult",
    "ConnectorValidationError",
    "FixtureConnector",
    "IngestionReport",
    "IngestionRun",
    "IngestionRunner",
    "LineageError",
    "Permission",
    "PermissionDenied",
    "PermissionGate",
    "PrivacyError",
    "RegistryError",
    "RunRecord",
    "SourcePolicy",
    "assert_aggregate_export",
    "detect_pii",
    "generalize_country",
    "generalize_role",
    "generalize_seniority",
    "load_registry",
    "minimize_record",
    "quarantine_invalid",
    "safe_aggregate",
    "sanitize_error",
    "sanitize_text",
    "validate_contract",
]
