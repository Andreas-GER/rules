# Google AI Studio – Project Context Registry iteration prompts

**Status:** Prompt sequence for the discovery prototype  
**Date:** 5 December 2026  
**Related:** ../ai/GOOGLE-AI-STUDIO-CONTEXT-REGISTRY-BUILD-PROMPT.md

Use one prompt at a time in the Google AI Studio Build chat. Review the diff/preview before starting the next step. Do not request backend, database, authentication, deployment or provider integrations during this discovery sequence.

## Prompt 1 – verify generated structure and build

Review the complete generated application against the original Project Context Registry build prompt. First inspect the file structure, app entry point, mock-data module and package dependencies. Do not redesign the app immediately. Fix compile/runtime errors, remove accidental server/Firebase/API/auth scaffolding and ensure the UI is driven only by the synthetic fixture file. Run the available build/check commands and report exact results. Do not claim checks that were not run.

## Prompt 2 – correct domain semantics

Audit every screen for the distinction between:
- management status, confirmed by a project owner;
- external source status, reported by a linked system;
- source authority for a particular information category;
- source freshness/last refresh;
- last management confirmation;
- manual reference versus mock snapshot versus not connected.

Fix any place where these concepts are merged, guessed or presented as a real integration. The Cloud-Migration conflict must show both values, timestamps and origins. Never auto-resolve it.

## Prompt 3 – validate the portfolio workflow

Walk the T-01 to T-08 tasks from the prototype test plan using the original fixture data. Fix search, combined filters, sorting, KPI derivation, empty states and project navigation. Do not add a generic task board, sprint features or more metrics just to fill space. Explain what data each KPI uses.

## Prompt 4 – validate project detail and source map

Walk T-02 to T-07. Make the project overview concise and scannable. Ensure the source map shows category, provider account, resource name, role, authority, link type, source freshness and last refresh. Ensure missing owner and stale/conflicting data are visible without making the project detail overwhelming.

## Prompt 5 – validate local actions and history

Walk T-09 to T-13. Verify local-only changes, confirmation dialogs, activity events, decision creation, JSON export and reset. Ensure all actions are reversible by reset and none suggests that an external source has changed. Add visible feedback for every action.

## Prompt 6 – visual and responsive refinement

Review screenshots at desktop width 1440 × 900, tablet width around 1024 px and mobile width around 390 px. Improve spacing, table readability, navigation, modal sizing, keyboard focus, contrast and wrapping. Do not reduce the amount of required information by hiding essential freshness/authority details. Keep the visual style professional and restrained.

## Prompt 7 – final acceptance review

Execute the complete acceptance checklist in the build prompt and all applicable tests in the prototype test plan. Produce a table with: criterion, pass/fail/not tested, evidence, and limitation. List build commands and actual output summaries. Inspect the final diff for accidental secrets, real URLs, backend setup, Firebase, API calls or credentials. Do not deploy or publish.

## Prompt 8 – handoff for another agent/developer

Create a concise handoff report with:
- current app purpose and scope;
- exact file structure;
- synthetic fixture assumptions;
- implemented screens and interactions;
- commands run and test outcomes;
- defects/open issues;
- explicit confirmation whether external services/backends were added;
- current Git repository, branch and commit only when read from the actual GitHub sync state.

Do not state “production ready”. The artifact is a product-discovery prototype.


## Prompt 9 – continue internationalization without regressions

Continue the bilingual UI work from the current repository state. Read `docs/architecture/INTERNATIONALIZATION-AND-LOCALIZATION.md`, `src/platform/i18n.tsx`, and the current Project Status first.

- Preserve the typed translation-key contract. Do not add raw UI strings to newly localized components.
- Keep English and German dictionaries structurally identical; add an automated missing/extra-key test to CI.
- Localize one bounded view at a time (common controls, dashboard, projects, documents, integrations, organization, customer/public portal, agent workspace).
- Include accessible names, empty states, errors, dialogs, confirmations, tooltips, search metadata and date/number/currency formatting.
- Never translate stable IDs, API codes, persisted enum values, audit event codes or machine-readable integration protocols.
- Do not infer currency from language. Use explicit ISO 4217 currency and explicit IANA time zone.
- Keep browser localStorage as prototype-only preference storage. Do not present it as authenticated multi-device user or tenant persistence.
- Add RTL-safe layout primitives and test long translated strings before claiming RTL support.
- Run the full CI workflow and record exact commit/run links. Do not merge a failing or unverified change.


## Prompt 10 – Extend the constrained Skin Builder safely

Use this prompt after the browser-local Skin Builder MVP is available.

> Inspect the current skin contract, runtime, builder, architecture document and tests before changing anything. Treat the schema-v1 allow-list as a security boundary: do not introduce arbitrary CSS, JavaScript, HTML, executable templates, external font URLs or remote assets. Keep transient draft preview styling separate from strict persisted-definition validation so incomplete form input cannot crash the editor; keep strict validation on every save, import and runtime apply. Preserve built-in skins and backwards compatibility for existing custom definitions.
>
> Work in small, reviewable increments. First improve the preview so it exercises real application components and representative states, then expand accessibility validation beyond the current four sample contrast pairs. Add keyboard/focus, zoom, long localized string and responsive-layout checks. Add missing-key tests for every supported locale.
>
> Do not pretend browser localStorage is tenant persistence. For any future server-backed skin feature, define the API, ownership model, tenant isolation/RLS, role/entitlement checks, immutable audit events, optimistic concurrency, version history and rollback before implementing the UI. Keep skin import/export compatible with the platform transfer envelope, validate before applying, and ensure an invalid package can never change the active skin.
>
> Update the architecture, project status, changelog, automated tests and this prompt collection in the same pull request. Report what is implemented, what CI actually ran, what is still only proposed, and what needs manual testing. Never claim production readiness from a frontend prototype.


## Prompt 11 – Skin Builder interaction and accessibility hardening

> Review the merged Skin Builder and the regression fixes in PR #30. Keep the preview resilient while users temporarily enter incomplete values. Never let a transient draft become the active skin before a successful validated save. Expand interaction tests for keyboard focus, screen-reader naming, file import errors, blocked localStorage and 200% zoom. Do not claim production accessibility based on color contrast unit tests alone. If adding a preview component, ensure typography, density, radius and color tokens are all represented and every token has a fallback. Document and test before merging.


## Prompt 12 – Continue skin persistence without weakening tenancy

> Inspect the merged Skin Builder, the skin persistence/versioning design, the PostgreSQL skin persistence spike and ADR-0002. Treat the SQL spike as disposable evidence only; do not copy it directly into production migrations or claim that a backend exists.
>
> Before adding application code, verify whether ADR-0002 has been accepted, which authenticated tenant identity the selected application driver/ORM can preserve, and how the credential broker, connection pool and user membership context are supplied. Never authorize from a client-supplied tenant ID or custom GUC. Keep tenant/user ownership, actor membership and audience permissions distinct.
>
> Preserve immutable SkinVersion rows. Updating a skin means adding a new validated version, not changing an old JSON definition. Publishing/assignment must be one authorized transaction and require an expected revision; rollback repoints to a previous version but must not delete history. Compute the canonical JSON digest server-side. Integrate imports with the signed transfer envelope; never import source ownership, grants or publication authority.
>
> Add real app driver/ORM tests, tenant/user permission tests, optimistic-concurrency races, audit events, entitlement enforcement and retention/restore behavior before proposing a production migration. Keep the existing browser-local builder working as a prototype fallback until server persistence is fully validated. Update the status, architecture, tests, changelog, issue and handoff in the same PR.
