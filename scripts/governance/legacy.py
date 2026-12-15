"""Guards for legacy dataset paths that predate the connector interface.

These paths are not allowed to be read or written without an explicit registry
permission. Unknown paths are denied rather than assumed safe.
"""
from __future__ import annotations

from pathlib import Path

from .permissions import Permission, PermissionDenied, PermissionGate

ROOT = Path(__file__).resolve().parents[2]

# Most specific prefixes/files first. A None source means governance metadata,
# not third-party data, and is allowed to be read by tooling.
PATH_RULES: tuple[tuple[str, str | None], ...] = (
    ("data/eurostat/", "eu_eurostat"),
    ("kaggle_release/eurostat/", "eu_eurostat"),
    ("data/ppp_rates.csv", "eu_eurostat"),
    ("data/source_registry.csv", None),
    ("data/dataset-metadata.json", None),
    ("kaggle_release/dataset-metadata.json", None),
    ("kaggle_release/README.md", None),
    ("kaggle_release/DATA_DICTIONARY.md", None),
    ("data/linkedin_data_roles_procesed.csv", "global_kaggle_linkedin_jobs"),
    ("data/linkedin_data_normalized.csv", "global_kaggle_linkedin_jobs"),
    ("data/global/kaggle_ds_salaries.csv", "global_kaggle_ds_salaries"),
    ("data/global/global_salaries_unified.csv", "global_kaggle_linkedin_jobs"),
    ("data/global_salaries_unified.csv", "global_kaggle_linkedin_jobs"),
    ("data/espana/spain_salaries_2026_unified.csv", "es_manfred_guide"),
    ("data/spain_salaries_2026_unified.csv", "es_manfred_guide"),
    ("data/espana/spain_tech_salaries_scraped.csv", "es_infojobs"),
    ("data/espana/glassdoor_spain.csv", "es_glassdoor"),
    ("data/espana/ofertas_empleo_spain.csv", "global_job_feeds"),
    ("data/analytics/", "global_kaggle_linkedin_jobs"),
    ("kaggle_release/analytics/", "global_kaggle_linkedin_jobs"),
)


def _relative_path(path: str | Path) -> str:
    candidate = Path(path)
    if not candidate.is_absolute():
        candidate = ROOT / candidate
    try:
        return candidate.resolve().relative_to(ROOT.resolve()).as_posix()
    except ValueError as exc:
        raise PermissionDenied(
            "legacy_path", Permission.ACCESS, "path is outside the repository"
        ) from exc


def source_for_path(path: str | Path) -> str | None:
    """Return the registered source for a legacy path, or raise if unknown."""
    relative = _relative_path(path)
    for prefix, source_id in PATH_RULES:
        if relative == prefix or relative.startswith(prefix):
            return source_id
    raise PermissionDenied(
        "legacy_path", Permission.ACCESS, f"unregistered legacy path: {relative}"
    )


def require_path(
    path: str | Path,
    permission: Permission = Permission.ACCESS,
    *,
    gate: PermissionGate | None = None,
) -> None:
    """Fail closed unless the path's source explicitly grants the operation."""
    source_id = source_for_path(path)
    if source_id is None:
        return
    (gate or PermissionGate()).require(source_id, permission)


def require_read(path: str | Path, *, gate: PermissionGate | None = None) -> None:
    require_path(path, Permission.ACCESS, gate=gate)


def require_write(path: str | Path, *, gate: PermissionGate | None = None) -> None:
    require_path(path, Permission.STORAGE, gate=gate)
