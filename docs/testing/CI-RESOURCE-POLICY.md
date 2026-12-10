# CI and test resource policy

**Status:** Repository operating standard  
**Applies to:** All contributors and AI agents  
**Primary objective:** Preserve limited GitHub Actions minutes without allowing quality or security defects to accumulate unnoticed.

## 1. Core principle

Use the cheapest reliable verification level first. Run fast checks locally during ordinary development. Use GitHub Actions for consolidated integration, release-candidate and explicitly requested verification—not as an automatic reaction to every small edit or agent iteration.

A commit, agent run or small development package is not by itself a reason to consume hosted CI minutes.

## 2. Verification levels

| Level | When | Where | Expected checks |
|---|---|---|---|
| L0 – Change-local | During each edit | Local environment | Focused unit test, type/syntax check, targeted static check |
| L1 – Work-package | Before handing off a coherent task | Local environment | Relevant tests, full test suite where feasible, lint/typecheck, production build |
| L2 – Integration checkpoint | After several related tasks or before merging a substantial milestone | Local first; hosted CI only when useful/available | Cross-feature tests, integration tests, migration checks, regression suite |
| L3 – Release candidate | Before creating a release tag/version | GitHub Actions | Full applicable CI matrix, production build, security/dependency checks, critical integration and migration tests |
| L4 – Post-release / scheduled | After release or at a deliberately chosen interval | GitHub Actions, only when justified | Smoke tests, backup/restore, compatibility and selected deeper tests |

Agents MUST NOT trigger hosted CI merely to validate each prompt iteration when the same checks can be run locally.

## 3. Default GitHub Actions trigger policy

- Routine development branches: no automatic hosted CI.
- Pull requests: do not automatically run the expensive full suite by default.
- Frontend CI: run manually via `workflow_dispatch` or on a version tag matching `v*`.
- Expensive PostgreSQL/RLS and tenant identity/scale workflows: manual dispatch only, normally at a relevant architecture/integration checkpoint or release candidate.
- Do not run the same workflow repeatedly for unchanged code.
- Prefer rerunning only failed jobs when a run failed for a transient infrastructure reason.
- Cancel superseded runs where concurrency controls are appropriate.
- A maintainer may temporarily enable a targeted automatic check when a specific risk justifies its recurring cost; record the reason and remove the exception when no longer needed.

This policy controls workflow triggers; it does not disable local testing or permit unverified releases.

## 4. Local verification is the normal development path

For the current React/TypeScript/Vite prototype, use the following sequence when the relevant dependencies are installed:

1. Focused test for the changed behavior.
2. `npm test`
3. `npm run lint`
4. `npm run build`

Run only the focused test while iterating. Run the broader local suite at coherent work-package completion. If time or environment prevents a check, record it as **not run**, never as passed.

For PostgreSQL/RLS, tenant isolation, migrations, import/export, licensing, authorization and other security-sensitive work, run the relevant disposable local test harness whenever available. If the local environment cannot reproduce the check, mark the verification gap explicitly and schedule the hosted workflow before merge/release as appropriate.

## 5. Release gate

Before creating a release tag or declaring a version release-ready:

- Confirm the working tree and target commit.
- Review the complete change set and dependency changes.
- Run all applicable local checks.
- Run the relevant GitHub Actions workflows once against the release candidate.
- Inspect actual workflow results and logs; a queued or skipped run is not a pass.
- Resolve failures or document a justified, approved exception.
- Record test names, commit SHA, workflow run URLs, pass/fail/skipped status and known limitations in the release record/changelog.
- Verify migrations, backup/restore and rollback implications for changes that affect persisted data.
- Do not publish a release solely because the version number was updated.

## 6. Failure handling and retry discipline

Classify failures before retrying:

- **Code failure:** fix locally, rerun the smallest relevant local check, then use one hosted run at the next justified checkpoint.
- **Infrastructure/runner failure:** inspect logs/status; retry only failed jobs where supported. Do not repeatedly rerun the whole workflow without new evidence.
- **Configuration or missing prerequisite:** correct the prerequisite before rerunning.
- **Flaky test:** capture reproduction details, create a follow-up issue, and do not silently treat a retry pass as proof that the flake is resolved.

A failed run is useful evidence. Preserve its URL and diagnosis.

## 7. Test selection and risk exceptions

Hosted CI may be justified before a release when a change touches:

- Authentication, authorization, tenant isolation or access control
- Database schema, RLS, migrations, connection pooling or data integrity
- Cryptography, secrets, encryption or key handling
- Import/export, backup, restore or destructive operations
- Build/release pipelines, dependency lockfiles or deployment configuration
- Critical integrations or compatibility boundaries

For these changes, use targeted local checks first and a targeted hosted run at the earliest meaningful integration checkpoint—not after every intermediate edit.

## 8. Required reporting

Every substantial task report MUST distinguish:

- Tests run locally and their exact outcomes
- Hosted workflows run and their URLs/outcomes
- Tests not run and why
- Known failures, flaky behavior and residual risk
- The next verification checkpoint

Never say "all tests passed" when only a subset was run.

## 9. Current repository caveat

The frontend workflow currently expects a committed `package-lock.json` and uses `npm ci`. The repository changelog has previously recorded that the generated lockfile artifact was not committed. Before relying on hosted frontend CI, verify that a reviewed lockfile is present on the target commit; otherwise the workflow will fail at its lockfile prerequisite. Do not generate or commit a lockfile merely to trigger CI—review dependency resolution and commit it as a deliberate reproducibility change.

## 10. Definition of done

A work package is complete only when its relevant local checks have been run or explicitly marked unavailable, documentation is updated, and remaining risks are visible. A release is complete only after the release gate above is satisfied.
