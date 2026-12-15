# Privacy and Aggregate Protection

`scripts/governance/privacy.py` applies conservative controls before normalization,
storage, logging or aggregate export. These controls reduce exposure but are **not** a
legal anonymization guarantee.

## Record minimization

`minimize_record()` drops direct identifiers and free text before processing. The
default safe field set keeps analytical salary fields only. Examples of dropped fields:

- names, email, phone, address, profile/job URLs, user IDs;
- company/employer names;
- job descriptions, notes, summaries and other free text.

`detect_pii()` flags identifier fields and values containing emails, URLs or phone
numbers. `sanitize_text()` also redacts secret-like patterns (`token=`, API keys,
passwords, bearer tokens) for logs and lineage errors.

## Aggregate release policy

`AggregationPolicy` defaults:

- minimum group size: **10**;
- small groups suppressed;
- complementary suppression enabled;
- countries generalized to coarse regions;
- roles generalized to role families;
- seniority generalized to early/mid/senior/leadership.

`safe_aggregate()` returns only groups at or above the threshold. If exactly one group
would be suppressed, complementary suppression removes the smallest remaining group to
reduce differencing risk. `assert_aggregate_export()` rejects identifier columns and
small cells.

## Pseudonymization

Keyed pseudonymization is not implemented. The preferred approach is to avoid direct
identifiers entirely; if a keyed pseudonym is ever required, it needs a documented
purpose, key management, retention and re-identification risk review.

## Logs and errors

Do not log raw response bodies, headers, cookies, credentials or free text. Use
`sanitize_error()` and the lineage record's sanitized error list. Tests must use
synthetic values only.
