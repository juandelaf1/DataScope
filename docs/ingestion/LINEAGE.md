# Ingestion Lineage, Validation and Quarantine

`scripts/governance/lineage.py` records one immutable JSON document per ingestion run
under `.local/lineage/` (gitignored). It is not a public dataset and must not contain
raw records, free text or credentials.

## Run record

Each record includes:

- `ingestion_run_id`, `source_id`, `status`;
- start/finish timestamps in UTC;
- received, accepted, rejected and quarantined counts;
- connector, schema and methodology versions;
- permission-review fingerprint (registry SHA-256 prefix);
- source reference and artifact SHA-256 hashes;
- sanitized errors;
- the permission decisions used for the run;
- optional output path.

The counts must satisfy:

```text
accepted + rejected + quarantined == received
```

`finish()` refuses to overwrite an existing run record. A failed/inconsistent record is
an error, not a reason to reuse the run ID.

## Contract validation

`validate_contract()` checks required fields (default: `role_normalized` and
`salary_eur`) and returns valid records plus sanitized invalid records. Invalid records
never include raw identifiers or free text.

## Quarantine

`quarantine_invalid()` requires `allow_storage` before writing. If storage is denied,
no directory or file is created. Quarantined JSONL contains minimized records only;
record the sanitized rejection reason in the caller/lineage. Prohibited content is not
written to quarantine.

## Artifacts

`add_artifact()` stores a SHA-256 hash, not the artifact itself. Store generated data
only in approved locations and never commit restricted/unapproved artifacts.
