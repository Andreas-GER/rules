# Universal software quality and acceptance catalogue

**Standard ID:** STD-SWP-005  
**Version:** 0.1.0  
**Status:** Reusable working baseline  
**Applies to:** Software projects, features, changes, releases and AI-assisted deliverables across platforms and providers.  
**Related standards:** [Universal software project standards](UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md), [Kickoff and quality gates](PROJECT-KICKOFF-AND-QUALITY-GATES.md), [AI agent operating rules](UNIVERSAL-AI-AGENT-OPERATING-RULES.md), [Universal AI prompt library](UNIVERSAL-AI-PROMPT-LIBRARY.md), [Universal AI agent evaluation framework](UNIVERSAL-AI-AGENT-EVALUATION-FRAMEWORK.md).

## 1. Purpose and governing principles

This catalogue defines how teams and AI agents assess whether work is sufficiently complete, safe and fit for its intended use. It is a reusable baseline, not a requirement to apply every check to every project.

1. Quality is demonstrated by evidence, not confidence, code volume or a green badge.
2. Acceptance criteria are agreed before implementation wherever practical.
3. Checks are proportionate to user impact, data sensitivity, exposure, complexity and reversibility.
4. A passing average MUST NOT hide a critical failure.
5. Untested, unavailable and not applicable are different states.
6. A tool-generated report is evidence only for what the tool actually checked.
7. Acceptance, release approval and production authorization remain with the designated human or authorized governance process.

Normative terms **MUST**, **MUST NOT**, **SHOULD**, **SHOULD NOT** and **MAY** express requirements.

## 2. Assessment states

Use these exact states for each criterion:

| State | Meaning |
|---|---|
| PASS | Criterion met; supporting evidence is recorded. |
| FAIL | Criterion not met; evidence or reproducible failure exists. |
| NOT TESTED | No adequate check was performed. |
| BLOCKED | Check could not be completed because of a dependency, access or environment issue. |
| N/A | Criterion genuinely does not apply; rationale is recorded. |

Do not convert NOT TESTED or BLOCKED into PASS. N/A requires a reason. If evidence is weak or incomplete, use NOT TESTED or BLOCKED rather than PASS.

### 2.1 Finding severity

| Severity | Meaning | Typical response |
|---|---|---|
| Critical | Likely severe harm, unauthorized access, major data loss, systemic compromise or unsafe operation. | Stop acceptance/release; escalate immediately. |
| High | Major feature failure, material security/privacy weakness, serious data integrity issue or broad user impact. | Fix or obtain explicit documented risk decision before release. |
| Medium | Significant but bounded defect, missing control or important usability/operational weakness. | Fix before release where core workflow or risk warrants; otherwise tracked owner-approved plan. |
| Low | Minor defect, polish or low-impact improvement. | Backlog with rationale and priority. |
| Observation | Non-defect note, uncertainty or improvement opportunity. | Record if useful; do not inflate defect counts. |

Severity is based on impact and realistic exploit/failure conditions, not on how difficult a fix is.

## 3. Risk-based assessment profiles

Select a profile at project intake and revise it when risk changes.

| Profile | Typical examples | Minimum assessment |
|---|---|---|
| R0 – Personal/experimental | Disposable prototype, local experiment, synthetic data only | Core behavior, obvious safety issues, reproducible run notes; label prototype limitations. |
| R1 – Low-risk utility | Personal script, small internal helper, non-sensitive data | Requirements, core tests, input/error handling, basic security, setup and recovery notes. |
| R2 – User-facing application | Desktop/mobile app, public website, internal business app | R1 plus accessibility, localization, privacy, compatibility, security review, regression and release checklist. |
| R3 – Sensitive/high-impact | Multi-tenant SaaS, financial/health/identity data, privileged admin tools, critical workflows | R2 plus documented threat model, authorization/tenant isolation tests, data lifecycle controls, dependency/supply-chain review, restore/rollback evidence, operational readiness and independent review. |

The profile is a minimum floor, not a guarantee of compliance. Applicable law, contracts, sector rules and organizational policies may require additional controls and specialist review.

## 4. Quality dimensions and baseline criteria

Tailor the table to the product. Every included criterion needs a result and evidence reference.

### 4.1 Product and functional correctness

- [ ] The user problem, intended users and expected outcome are explicit.
- [ ] Requirements and acceptance criteria are traceable to the delivered behavior.
- [ ] Primary user journeys work end to end in the supported environment.
- [ ] Positive, negative, boundary, empty, loading and error states are handled as applicable.
- [ ] Validation and business rules are enforced at the authoritative layer, not only in the UI.
- [ ] Permissions and role-dependent behavior match the requirements.
- [ ] Errors are understandable and do not expose secrets or sensitive internals.
- [ ] No unapproved placeholder, mock, demo data or fake integration is presented as production functionality.
- [ ] Known defects and deferred scope are documented.

**Evidence examples:** acceptance-test results, reproducible scenarios, API responses, screenshots/video where appropriate, issue references.

### 4.2 Architecture and maintainability

- [ ] Responsibilities and module boundaries are understandable.
- [ ] Dependencies follow the documented architecture and do not create avoidable cycles.
- [ ] Interfaces and data contracts are explicit and validated.
- [ ] Provider-specific behavior is isolated behind adapters where portability is required.
- [ ] Configuration is separated from source code; secrets are not committed.
- [ ] Data ownership, schema changes and migrations are documented.
- [ ] Complexity is proportionate; no unnecessary distributed architecture or dependencies.
- [ ] Important decisions and deviations are recorded.
- [ ] Another contributor can locate relevant code and understand how to change it.

**Evidence examples:** architecture diagrams, ADRs, dependency reports, static analysis, code review findings.

### 4.3 Security and privacy

- [ ] Authentication and authorization are enforced on trusted server/service boundaries where applicable.
- [ ] Access is least-privilege and deny-by-default for protected resources.
- [ ] User-controlled input is validated and safely encoded/handled.
- [ ] Secrets, tokens and credentials are not exposed in source, logs, client bundles or artifacts.
- [ ] Sensitive data is minimized, protected in transit and at rest as required.
- [ ] Retention, deletion, export, backup and support access are understood.
- [ ] Logs and telemetry avoid unnecessary personal or confidential data.
- [ ] Dependencies and build artifacts receive risk-appropriate supply-chain checks.
- [ ] Threats such as injection, insecure direct object references, privilege escalation and tenant escape are considered.
- [ ] AI-connected features treat retrieved content and model output as untrusted; tool permissions and consequential actions are bounded.

**Evidence examples:** threat model, permission tests, dependency/security scan output, data-flow map, configuration inspection. A scan alone does not establish security.

### 4.4 Reliability and data integrity

- [ ] Failure paths and external dependency outages are handled predictably.
- [ ] Retries, timeouts and idempotency are appropriate for the operation.
- [ ] Concurrent updates and duplicate requests cannot silently corrupt data.
- [ ] Critical writes have clear transaction and consistency behavior.
- [ ] Backup and restore approach matches data importance.
- [ ] Migrations are repeatable and have a recovery strategy.
- [ ] Critical background jobs and integrations expose failure state.
- [ ] Recovery behavior has been tested where risk warrants it.

**Evidence examples:** integration tests, migration test logs, restore exercise, failure-injection results, operational runbook.

### 4.5 Performance and resource use

- [ ] Expected workload and important performance targets are defined where needed.
- [ ] Key workflows have no known unacceptable latency or resource issue.
- [ ] Large datasets, pagination and expensive queries are handled appropriately.
- [ ] Memory, CPU, storage, network and model/API usage are reasonable.
- [ ] Caching and concurrency do not compromise correctness or privacy.
- [ ] Rate limits, quotas and cost controls exist for metered services where relevant.

Do not invent performance targets after the fact. Record test workload, environment and measurement method; distinguish estimates from measurements.

### 4.6 UX, accessibility and compatibility

- [ ] Primary tasks are discoverable and understandable.
- [ ] Keyboard operation, focus order and visible focus are usable.
- [ ] Semantic labels and accessible names are present.
- [ ] Contrast, zoom/reflow, errors and status messages are addressed.
- [ ] Touch targets and responsive layouts suit supported devices.
- [ ] Motion and animation respect user preferences where applicable.
- [ ] Supported browsers, operating systems, devices and assistive technologies are defined and tested proportionately.
- [ ] WCAG 2.2 AA is the default target for web interfaces unless a documented, justified alternative applies.

Automated accessibility scans are useful but do not replace manual keyboard and assistive-technology checks.

### 4.7 Internationalization and localization

- [ ] User-facing strings are externalized when localization is required.
- [ ] English is the default/fallback unless the project owner explicitly chooses another strategy.
- [ ] Locale identifiers use BCP 47 where applicable.
- [ ] Dates, times, numbers, currencies and units use locale-aware formatting.
- [ ] Time storage and scheduling distinguish UTC instants from IANA time zones.
- [ ] Text expansion, pluralization and long labels are considered.
- [ ] Locale fallback is deterministic and missing translations are detectable.
- [ ] RTL support is assessed when target markets require it.

### 4.8 Documentation and operational readiness

- [ ] Setup and supported runtime versions are documented.
- [ ] Configuration variables and safe example values are documented.
- [ ] Build, test and run commands are accurate.
- [ ] API/interface and data changes are documented.
- [ ] Known limitations and troubleshooting steps are available.
- [ ] Monitoring, logs, alerts and support ownership are defined for operated services.
- [ ] Deployment, rollback and recovery procedures exist where relevant.
- [ ] Changelog, version and handoff reflect the actual delivered state.

## 5. Test evidence requirements

For every executed check, record:

- Check name and requirement/risk it covers.
- Exact command, procedure or test case.
- Commit/build/version under test.
- Environment and relevant runtime/browser/device version.
- Start date/time and time zone when material.
- Result: PASS, FAIL, BLOCKED or NOT RUN.
- Concise output, report link or reproducible evidence.
- Known limitations, exclusions, flaky behavior and skipped coverage.

A test result applies only to the artifact and environment actually tested. A test on an earlier commit does not automatically validate a later change.

### 5.1 Minimum test layers by application type

| Application type | Typical minimum layers |
|---|---|
| Script/CLI | Unit or function tests for core logic, input/error cases, smoke test, packaging/run instructions |
| Desktop app | Core logic tests, UI workflow tests, supported OS/package smoke tests, upgrade/uninstall checks where relevant |
| Mobile app | Logic tests, UI/device tests, permission/offline/network cases, supported OS/device coverage |
| Web app | Unit, integration/API, end-to-end critical journeys, browser/responsive checks, accessibility and security checks |
| SaaS/multi-tenant | Web baseline plus tenant-isolation, authorization, concurrency, migration, backup/restore and operational tests |
| AI-enabled product | Deterministic application tests plus evaluation of output quality, adversarial/prompt-injection tests, tool authorization, privacy and cost controls |

The table is a guide. Project risks and requirements determine the actual test plan.

## 6. Definition of Done

A task is DONE only when all applicable conditions below are satisfied or an authorized exception is documented:

- [ ] Scope and acceptance criteria are clear.
- [ ] Implementation meets the agreed criteria.
- [ ] Relevant tests/checks have been run and evidence recorded.
- [ ] No unresolved Critical finding remains.
- [ ] High findings are fixed or explicitly risk-accepted by the authorized owner.
- [ ] Security, privacy, accessibility and localization impacts have been considered.
- [ ] Documentation and operational notes are updated where needed.
- [ ] Diff/review confirms no unrelated or accidental changes.
- [ ] Changes are saved in the agreed durable location and handoff is complete.
- [ ] No prohibited or unapproved action was performed.

If required checks are blocked or not run, status MUST be PARTIAL, BLOCKED or NOT VERIFIED—not DONE.

## 7. Release acceptance and decision rules

A release assessment MUST include:

1. Exact release candidate identifier (commit, tag, build or artifact hash).
2. Scope and requirements included.
3. Results for all mandatory quality criteria.
4. Open defects and residual risks.
5. Migration, backup, rollback and recovery readiness where applicable.
6. Monitoring, support and communication readiness.
7. Explicit recommendation: GO, CONDITIONAL GO or NO-GO.
8. Named authorized approver and recorded decision.

### 7.1 Mandatory NO-GO conditions

Unless an authorized policy defines a safer alternative, do not recommend release when:

- A Critical security, privacy, safety or data-integrity issue remains.
- A core acceptance criterion fails.
- Access control or tenant isolation is unverified for a system that relies on it to protect data.
- A destructive migration has no tested recovery path where recovery is required.
- The release artifact cannot be identified or does not match the tested artifact.
- A material required test is blocked and the risk has not been explicitly accepted.
- Legal, contractual or regulatory release requirements are unresolved.

A CONDITIONAL GO must name the condition, owner, deadline/trigger and rollback or containment plan. A recommendation is not authorization to release.

## 8. Risk acceptance and exceptions

Every exception MUST record:
- Criterion waived or changed.
- Reason and evidence.
- Affected users, data and systems.
- Residual risk and compensating controls.
- Responsible risk owner and approval date.
- Expiry/review date or condition for closure.

An AI agent MUST NOT approve its own exception or accept organizational risk on behalf of the owner.

## 9. Reusable acceptance report

Copy this template into a pull request, release record or handoff.

```markdown
# Quality and acceptance report

- Project:
- Feature/release:
- Candidate commit/build:
- Assessment date:
- Assessor:
- Risk profile: R0 / R1 / R2 / R3
- Scope and exclusions:

## Summary
- Overall status: DONE / PARTIAL / BLOCKED / FAILED / NOT VERIFIED
- Recommendation: GO / CONDITIONAL GO / NO-GO / NOT APPLICABLE
- Critical findings:
- High findings:
- Main residual risks:

## Criteria
| Dimension / criterion | State | Evidence | Finding / rationale |
|---|---|---|---|
| Functional correctness | | | |
| Architecture / maintainability | | | |
| Security / privacy | | | |
| Reliability / data integrity | | | |
| Performance / resources | | | |
| UX / accessibility | | | |
| Internationalization | | | |
| Documentation / operations | | | |

## Checks
| Check / command | Artifact and environment | Result | Evidence / limitations |
|---|---|---|---|

## Open findings and exceptions
| ID | Severity | Description | Owner | Due / review date | Approval |
|---|---|---|---|---|---|

## Approval
- Authorized approver:
- Decision:
- Date:
- Conditions:
```

## 10. AI-agent quality reporting rules

AI agents applying this catalogue MUST:

1. Select and state the risk profile and assessment scope.
2. Map each applicable criterion to actual evidence.
3. Use the exact assessment states; never infer PASS from absence of a reported failure.
4. Report commands and checks actually executed, including failures and skipped checks.
5. Avoid fabricated scores, percentages, coverage claims or compliance certifications.
6. Identify gaps in access, environment, test data or tool capability.
7. Separate technical findings from risk acceptance and release authorization.
8. Stop and escalate when a Critical issue or unsafe condition is found.
9. Preserve test reports and relevant artifacts in the project's agreed durable record.
10. State what was not assessed.

## 11. Adoption and maintenance

Adopt the catalogue by selecting a risk profile and tailoring the applicable criteria at project kickoff. Keep mandatory criteria small and meaningful. Add domain-specific checks for regulated, safety-critical, financial, healthcare or other high-impact environments with qualified review.

Review this baseline when recurring defects, incidents, architecture changes or new platform risks reveal a gap. Record material revisions in the repository changelog. This catalogue is not itself a legal certification, security guarantee or substitute for specialist assessment.
