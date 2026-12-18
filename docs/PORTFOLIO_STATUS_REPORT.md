# DataScope — Portfolio Status Report

Author: Juan de la Fuente
Date: 18 December 2026

## 1. What DataScope is

DataScope is my salary and labour-market intelligence project, built Spain-first and
designed to be multi-market from the start. I collect, prepare, analyse and visualise
salary information for technology roles, with reproducible data engineering, analytics
engineering, statistics, BI, data quality, privacy controls and data governance at the
centre of the work. The interactive dashboard and platform are a core part of the final
product.

I have deliberately kept the following out of scope for the current phase: an applicant
tracking system, a job portal, a candidate/CV repository, a matching engine,
employer-intelligence productisation, a production deployment, and any use of public
salary benchmarks that are not based on eligible, approved evidence.

## 2. What I have built

### Verified claims and release integrity

I built a reproducible verified-claims generator, a continuous-integration check that
validates those claims, and a reconciliation between my public claims and the evidence
behind them. A claim is only published when I can regenerate and verify it.

### Spain data foundation

I defined canonical evidence semantics and a salary-observation contract, built a
source registry with governance metadata, and corrected the role taxonomy — in
particular, keeping Analytics Engineer distinct from Data Analyst. I also implemented a
purchasing-power proxy based on a GDP-per-capita ratio. I label it as a proxy at all
times; it is not official purchasing-power parity. I wrote a salary-contract validator,
a reproducible Spain profiling flow, and a conservative historical-evidence migration
whose outputs stay local and out of version control.

### Engineering operations

I put in place an agent operating protocol, this reporting discipline, corrected
roadmap documentation, CI reports, a Docker build smoke test, automated dependency
updates (monthly, grouped minor/patch updates, major updates separate, no auto-merge),
repository security settings, branch protection, labels, milestones and a maintained
backlog. The Docker image is built only as a smoke test: it is never published, and it
copies only an explicit allowlist of approved data (Eurostat context data and the
source registry). Restricted and unapproved datasets are excluded from the image.

### Ingestion, source governance and privacy foundation

The most recent phase is a governed ingestion foundation:

- **Permission gate.** Every source must carry explicit per-operation authorization:
  access, collection, storage, processing, retention and redaction. I treat
  `review_required`, `restricted` and `blocked` as not approved, unknown sources fail
  closed, and I do not treat the presence of a `robots.txt` file as legal authorization.
- **Connector interface.** I defined a single connector interface so that any future
  source connection goes through the same authorization, quarantine, lineage and
  validation path. No real source connector is authorized or registered today.
- **Privacy controls.** Quarantine never contains prohibited content; rejections are
  recorded as sanitized reasons.
- **Lineage and validation.** Every dataset path is mapped to a source identity and the
  operations it requires; unknown or mixed derived datasets are denied by default.
- **Manual automation.** I built an operator-driven automation command with a safe
  dry-run default. Nothing runs against a real source without an explicit decision.
- **Source audits.** I audited a candidate collection tool against my governance rules
  and recorded the findings. That tool is not a dependency of this project and does not
  determine the legality of any source; a documented per-operation authorization is
  always required before any connection.

### Presentation

I publish a static portfolio site with salary-range visualisations by role, a country
comparison using the purchasing-power proxy, seniority progression, salary
distribution, a heatmap of median salary by role and country, and a geographic view:

- https://juandelaf1.github.io/DataScope/
- https://juandelaf1.github.io/DataScope/map.html

## 3. Current state

| Capability | State |
|---|---|
| Verified-claims generator and CI check | Implemented, tested, validated |
| Spain source registry, evidence semantics and contract | Implemented, validated |
| Role taxonomy normalisation | Implemented, tested |
| Eurostat purchasing-power proxy context | Implemented, as a labelled proxy |
| Spain profiling and conservative migration | Implemented, tested; outputs local |
| CI: linting, verified claims, tests, coverage, notebook parsing | Implemented, validated |
| Docker build smoke test | Implemented, validated; build only, never published |
| Project status and engineering-operations records | Implemented, validated |
| Ingestion governance foundation (permission gate, connector interface, privacy, lineage/validation, manual automation) | Foundation implemented and validated |
| Salary analytics | Implemented and tested, eligibility-gated; no eligible dataset in the repository yet, so no benchmark is published |
| Platform pages (overview, explorer, role comparison, geography, methodology) | Implemented and tested; they show an explicit no-data state until eligible data exists |
| Production deployment and image publication | Blocked pending a hosting decision and a completed rights review |
| Public salary benchmarks | Not approved; no eligible approved observed evidence exists yet |

## 4. Limitations and open decisions

I am explicit about what is not finished:

- Historical datasets do not yet carry the full canonical evidence and governance
  columns. Gross/net, original currency and period, and source record identifiers are
  not fully recoverable for every historical row.
- I flagged heuristic duplicate keys in a historical Spain dataset; I did not confirm
  them as duplicates and I did not delete them.
- Restricted datasets were removed from the current tree and are blocked from
  re-addition, but historical copies remain reachable in old history, clones, forks
  and caches. I do not claim that exposure is resolved; any history rewrite would
  require my explicit approval as owner.
- Several candidate sources still require a legal and redistribution review before I
  can connect to them. Aggregation does not equal redistribution permission.
- The Docker image must not be published until the hosting and rights review is
  complete, even though restricted data is now excluded from it.

## 5. Next steps

1. Complete the hosting/deployment decision and the data-rights review.
2. Authorize, per source and per operation, any real source connection — with the
   registry remaining deny-by-default until then.
3. Feed the analytics and platform pages only with eligible approved observations;
   until such a dataset exists they remain in their explicit no-data state.

## 6. How to verify my work

- Run the test suite and the verified-claims check locally; both are part of CI.
- Inspect the source registry, the ingestion and privacy documentation, and the
  lineage and validation rules under `docs/ingestion/`.
- Confirm that excluded datasets are absent from the Docker build context.
- Re-count open dependency alerts after any future dependency change rather than
  reusing historical figures.
