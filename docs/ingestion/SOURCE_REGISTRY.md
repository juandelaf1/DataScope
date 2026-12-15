# Source Registry and Permission Semantics

`data/source_registry.csv` is the machine-readable source of truth for source
authorization. The permission gate (`scripts/governance/permissions.py`) fails closed:
missing registry, missing columns, duplicate IDs, malformed booleans, unknown sources and
expired authorizations all deny access.

## Permission columns

| Column | Meaning |
|---|---|
| `allow_access` | Read or otherwise access the source. |
| `allow_collection` | Download, request or collect records. |
| `allow_storage` | Persist raw or intermediate records. |
| `allow_processing` | Transform, normalize or analyze records. |
| `allow_retention` | Keep records beyond the immediate operation. |
| `allow_redistribution` | Publish, export or redistribute records. |

These permissions are independent. Access does not imply collection; collection does not
imply storage; storage does not imply redistribution. Aggregation does not imply
redistribution permission.

## Status and expiry

A row is usable only when:

1. `terms_review_status` is `reviewed` (not `pending`, `review_required`, `restricted` or
   `blocked`).
2. `license_status` is not `unknown`, `review_required`, `restricted` or `blocked`.
3. `authorization_expires_at` is empty or not earlier than the check date.
4. The requested `allow_*` column is true.
5. For redistribution, `redistribution_status` is not review-required/restricted/quarantined.

`authorization_evidence` records why the values were set. It is not a substitute for the
underlying terms or legal review. `robots.txt` is not legal authorization.

## Current conservative state

Only `eu_eurostat` is approved, and only for the operations recorded in its row. Its
`allow_redistribution` is false: the existing approval is for aggregated context, not raw
redistribution. All other sources are denied until documented evidence supports the
specific operation.

## Legacy paths

`scripts/governance/legacy.py` maps known legacy paths to source IDs and requires the gate
before reads/writes. Unknown paths are denied. This prevents old loaders, notebooks,
exports and dashboard utilities from bypassing the gate while the connector interface is
built.
