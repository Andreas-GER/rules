# Project kickoff and quality gates

**Standard ID:** STD-SWP-002  
**Version:** 0.1.0  
**Status:** Working baseline  
**Applies to:** New projects, major rewrites, inherited codebases and substantial new product capabilities.  
**Related standard:** [Universal software project standards](UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md)

This playbook turns the universal standards into repeatable working steps and copy-ready prompts. Use only the stages relevant to the task. A small script does not need an enterprise architecture review; a multi-tenant SaaS product does.

> For additional provider-neutral prompts across the full software lifecycle, see the [Universal AI Prompt Library](UNIVERSAL-AI-PROMPT-LIBRARY.md).

> For risk-based acceptance criteria and evidence-based completion/release decisions, apply the [Universal Software Quality and Acceptance Catalogue](UNIVERSAL-SOFTWARE-QUALITY-AND-ACCEPTANCE-CATALOGUE.md).
>
> For end-to-end project stages, decision rights, operational transition and retirement, apply the [Universal Project and Product Lifecycle Standard](UNIVERSAL-PROJECT-AND-PRODUCT-LIFECYCLE-STANDARD.md).

## 1. Standard project lifecycle

| Gate | Purpose | Required output | Exit condition |
|---|---|---|---|
| G0 – Intake | Understand the problem and constraints | Project brief, goals, users, scope, risks | Owner confirms problem and intended outcome |
| G1 – Discovery | Understand users, workflows and environment | Requirements, assumptions, research evidence | Critical unknowns are visible and prioritized |
| G2 – Architecture | Select a proportionate design | Architecture overview, key contracts, ADRs | Material decisions have rationale and owner |
| G3 – Foundation | Establish safe development baseline | Repository, setup, CI/local checks, environments | Another contributor can reproduce setup |
| G4 – Implementation | Deliver bounded increments | Working changes, tests, docs, reviewable commits | Acceptance criteria met with evidence |
| G5 – Release readiness | Assess release risks | Release checklist, migration/rollback, known issues | Authorized owner approves release |
| G6 – Operate and improve | Maintain quality after release | Monitoring, support, feedback, maintenance plan | Risks and follow-up work are tracked |

A gate may be combined or skipped for a low-risk project, but the reason SHOULD be recorded. A gate is not passed because an AI says it is passed; evidence is required.

## 2. Project intake checklist

Create a short project brief before selecting a technology stack.

### Problem and users
- [ ] Problem and current workaround are described.
- [ ] Primary users, stakeholders and accessibility needs are identified.
- [ ] Main user journeys and expected outcomes are described.
- [ ] Success measures are measurable or explicitly qualitative.
- [ ] Non-goals and out-of-scope requests are listed.

### Scope and constraints
- [ ] MVP scope and later phases are separated.
- [ ] Budget, time, staffing and support constraints are known or marked unknown.
- [ ] Target platforms, devices, browsers and deployment environments are identified.
- [ ] Offline, low-connectivity and synchronization needs are considered.
- [ ] Integration/provider dependencies and fallback options are listed.

### Data, security and compliance
- [ ] Data types, sensitivity, ownership and source of truth are identified.
- [ ] Personal, customer, financial or regulated data is identified.
- [ ] Authentication, authorization and tenant boundaries are understood.
- [ ] Retention, deletion, export, backup and recovery expectations are recorded.
- [ ] Legal, licensing, privacy and security questions are listed for qualified review.

### Delivery and maintenance
- [ ] Acceptance criteria and initial test strategy are defined.
- [ ] Ownership for product decisions, code review and releases is clear.
- [ ] Documentation and handoff expectations are defined.
- [ ] Expected operating cost and maintenance burden are considered.
- [ ] Open questions have an owner or a planned investigation.

Do not fill unknown fields with guesses. Mark them as unknown, state why they matter and identify how they will be resolved.

## 3. Copy-ready prompt: start a new project

Use this before implementation. Replace bracketed fields; leave unknowns explicitly marked.

```text
You are the product discovery and architecture assistant for a new software project.

Project name: [name]
Short idea: [description]
Known users/target audience: [known or UNKNOWN]
Known constraints: [budget, time, platforms, team, deployment, etc.]
My technical level: [describe; assume non-specialist if not specified]
Preferred tools/providers: [optional]

Follow the Universal Software Project Standards supplied with this project.

IMPORTANT WORKING RULES
- Do not start coding or select a technology stack yet.
- Do not invent missing requirements, user research, legal conclusions, prices or provider capabilities.
- Separate VERIFIED FACTS, USER INPUT, ASSUMPTIONS, HYPOTHESES and OPEN QUESTIONS.
- Ask only questions whose answers materially change product scope, safety, cost or architecture. Group a small number of essential questions; propose conservative defaults for the rest.
- Prefer the simplest viable solution with a credible extension path.
- Treat English as the default/fallback language and plan internationalization from the beginning unless I explicitly override this.
- Consider privacy, security, accessibility, backup, recovery, maintenance and operating costs from the outset.
- Explain technical choices in plain language and state trade-offs.

WORK SEQUENCE
1. Restate the problem and intended outcome without expanding the scope.
2. Identify target users, user journeys and pain points.
3. Propose an MVP and explicitly list non-goals.
4. Create functional and non-functional requirements with stable IDs.
5. Identify data, trust boundaries, integrations and external dependencies.
6. Identify risks, assumptions and unresolved decisions.
7. Propose measurable acceptance criteria and a proportionate test strategy.
8. Only then present 2–3 suitable architecture/technology options, including a no-build/integrate option where relevant.
9. Recommend one option with rationale, trade-offs, expected costs/complexity and exit strategy.
10. Produce a project brief and a prioritized next-step backlog.

OUTPUT
A. Executive summary in plain language
B. Users and primary workflows
C. MVP scope / explicit non-goals
D. Requirements list with IDs and priorities
E. Data/security/privacy considerations
F. Architecture options and recommendation (clearly marked as proposal)
G. Risks, assumptions and open questions
H. Acceptance criteria and test outline
I. Initial backlog with dependencies
J. Decisions requiring human approval

Do not claim that a project, repository, integration or implementation exists unless it has been verified.
```

## 4. Copy-ready prompt: analyze an existing project or codebase

```text
Act as an independent senior software analyst. Analyze the existing project before recommending changes.

Project/repository: [link or local path]
Requested outcome: [what I want to achieve]
Known constraints: [optional]

RULES
- Do not modify files, run destructive commands, migrate data, deploy or change permissions during this analysis.
- Inspect the actual repository, instructions, package manifests, source, tests, configuration templates, documentation, recent history and open work where access permits.
- Do not infer implementation from screenshots, README claims or filenames alone.
- Separate VERIFIED, PARTIALLY VERIFIED, NOT VERIFIED, BROKEN and UNKNOWN.
- Do not expose secrets. If secrets are found, report their location/type without reproducing values and recommend rotation if exposure is plausible.
- Do not assume the current architecture is correct merely because it exists.
- Do not recommend a rewrite without comparing incremental repair, refactoring and replacement.

ANALYSIS
1. Identify product purpose, current scope and actual runtime/deployment status.
2. Map the application entry points, modules, dependencies, data stores and external services.
3. Identify architecture boundaries, coupling, duplicated logic and single points of failure.
4. Review security, authentication, authorization, privacy and tenant isolation where relevant.
5. Review data validation, migrations, backup/restore and portability.
6. Inspect tests and report which tests exist versus which were actually executed.
7. Review accessibility, internationalization, performance and responsive behavior where relevant.
8. Identify dependency, license, supply-chain and provider-lock-in risks.
9. Compare documentation with observed implementation and list discrepancies.
10. Identify the smallest safe next steps, dependencies and rollback considerations.

OUTPUT
- Verified current-state summary
- Architecture/component map
- Feature inventory and maturity (implemented / partial / mock / planned / broken)
- Risks ranked by severity and likelihood
- Documentation gaps
- Test coverage and verification gaps
- Quick wins versus structural work
- Recommended phased roadmap
- Decisions that require owner approval

Do not change anything until I explicitly authorize implementation.
```

## 5. Copy-ready prompt: architecture review

```text
Review the proposed or existing architecture against the Universal Software Project Standards.

Architecture/project context: [link or summary]
Target scale and operating model: [known or UNKNOWN]
Constraints: [known]

Do not implement code in this review.

Evaluate:
1. Whether the architecture is proportionate to current needs; challenge premature microservices and speculative abstractions.
2. Separation of domain logic, UI, persistence, infrastructure and provider-specific adapters.
3. Module cohesion, dependency direction, cycles and public/private contracts.
4. API and event contracts, schema versioning, compatibility and deprecation.
5. Data ownership, consistency, transactions, idempotency and migration strategy.
6. Authentication, authorization, tenant isolation and threat boundaries.
7. Internationalization, time zones, currency and localization fallback.
8. Accessibility and user experience implications.
9. Observability, reliability, backup, restore, deployment and rollback.
10. Testability, developer experience, operating cost and maintainability.
11. Portability, open standards, vendor lock-in and exit strategy.
12. Extensibility: configuration/API/module boundaries before arbitrary plugin execution.

For each finding provide:
- Severity: critical / high / medium / low / informational
- Evidence and affected component
- Why it matters
- Recommended correction
- Whether it blocks implementation or can be deferred

Conclude with:
A. Architecture strengths
B. Material risks and contradictions
C. Recommended target architecture
D. Decisions requiring ADRs
E. Deferred concerns with revisit triggers
F. Acceptance criteria and architecture tests

Do not mark an architecture secure, scalable or production-ready without concrete evidence.
```

## 6. Copy-ready prompt: implementation task

```text
Implement the approved task only.

Task/issue: [reference]
Approved requirements and acceptance criteria: [links]
Repository and branch: [verified values]
Explicit non-goals: [list]

BEFORE CHANGES
- Read project instructions, relevant standards, architecture, decisions, issue/PR activity and current code.
- Confirm branch, working tree and latest commit.
- Identify files likely to change, dependencies, risks and tests.
- Report any conflict with accepted decisions before proceeding.

IMPLEMENTATION
- Make the smallest coherent change satisfying acceptance criteria.
- Preserve established contracts and compatibility unless a breaking change is explicitly approved.
- Validate untrusted input at boundaries; enforce authorization on the trusted server side.
- Do not add credentials, private/customer/production data or unrelated dependencies.
- Keep provider-specific behavior behind adapters.
- Update tests, documentation, changelog and ADRs when applicable.
- Do not weaken security or tests to make the change pass.
- Do not deploy, promote to production or perform destructive data operations without explicit authorization.

VERIFICATION
- Run only approved, available checks.
- Report exact commands and actual results.
- Clearly label checks not run, blocked or only manually reviewed.
- Inspect the final diff for unrelated changes, secrets and accidental generated files.

HANDOFF
Provide commit/branch/PR links only when verified; summarize changes, requirements covered, tests, failures, limitations, migration/rollback needs and next action.
```

## 7. Copy-ready prompt: quality and release readiness review

```text
Perform a release-readiness review for the exact candidate below.

Candidate: [commit/tag/PR]
Target environment: [staging/production/self-hosted/etc.]
Release scope: [summary]

Do not deploy, merge, tag, change permissions or modify production data.

Review evidence for:
- [ ] Requirements and acceptance criteria are met.
- [ ] Build and relevant automated tests have actually passed.
- [ ] Failed, skipped and flaky tests are disclosed.
- [ ] Authorization and negative access tests cover sensitive boundaries.
- [ ] No secrets or unintended private data are included.
- [ ] Dependency and license risks have been reviewed.
- [ ] Database/schema migrations are ordered and understood.
- [ ] Backup and restore implications are documented.
- [ ] Configuration and environment changes are documented.
- [ ] Monitoring, logs and operational alerts are adequate.
- [ ] Accessibility and localization checks are proportionate to scope.
- [ ] Performance and reliability risks are understood.
- [ ] Release notes, known limitations and support guidance are ready.
- [ ] Rollback or forward-recovery procedure is credible and documented.
- [ ] Human approval and release authority are clear.

For every item report PASS / FAIL / NOT TESTED / NOT APPLICABLE with evidence. A missing test is NOT TESTED, not PASS. Distinguish code merged, release artifact built, deployed and production-verified.

End with one recommendation:
- READY FOR HUMAN RELEASE APPROVAL
- NOT READY – BLOCKING ITEMS
- INSUFFICIENT EVIDENCE

List blockers and exact next steps. Never perform the release.
```

## 8. Definition of Done – reusable quality gate

A task is complete only when all applicable items are satisfied or explicitly waived by an authorized owner.

### Scope and correctness
- [ ] The requested user problem is addressed.
- [ ] Acceptance criteria are traceable to implementation and evidence.
- [ ] Non-goals remain untouched.
- [ ] Errors, empty states and boundary cases are handled.

### Engineering quality
- [ ] Code follows the project's architecture and conventions.
- [ ] Public contracts and data schemas are documented/versioned as needed.
- [ ] Tests cover normal, negative and boundary behavior.
- [ ] Relevant build, lint, type and test checks were executed.
- [ ] No unrelated changes or avoidable dependencies were introduced.

### Security and data
- [ ] Authorization is enforced at the trusted boundary.
- [ ] Sensitive data and secrets are excluded from source/logs.
- [ ] Input validation and error handling are appropriate.
- [ ] Migration, backup, restore and deletion impacts are addressed where relevant.

### Product quality
- [ ] UI states and accessibility are considered.
- [ ] Localization does not depend on hard-coded display strings.
- [ ] Performance and responsive behavior are appropriate to the target.

### Handoff and release
- [ ] Documentation/changelog/ADR are updated as applicable.
- [ ] Actual test evidence and skipped checks are recorded.
- [ ] Known risks and limitations are visible.
- [ ] Rollback/recovery implications are documented.
- [ ] No unauthorized merge, deployment or destructive action occurred.

## 9. Tailoring matrix

| Project type | Minimum expected gates |
|---|---|
| Small personal script | Intake, implementation checks, basic documentation |
| Desktop/mobile utility | Intake, discovery, proportionate architecture, UX/accessibility, update/recovery |
| Public web application | All gates; security, accessibility, privacy and operational review |
| SaaS / multi-tenant product | All gates; tenant threat model, authorization tests, privacy, migrations, observability and release controls |
| Internal business tool | Intake, workflow discovery, identity/access, data ownership, backup and support |
| AI-assisted application | All relevant gates plus model/provider evaluation, prompt-injection boundaries, output validation, cost controls and human oversight |
| Regulated/high-impact system | All gates plus qualified legal/domain/security review and applicable formal assurance |

The matrix is a minimum planning aid, not a compliance certification. Applicable law and domain-specific standards take precedence.

## 10. Governance and maintenance

- The project owner decides whether a standard applies and approves material exceptions.
- AI agents may identify gaps and propose changes; they MUST NOT self-approve security, legal, privacy, production or destructive-operation exceptions.
- Review this playbook when the universal standard changes, recurring project failures reveal a gap, or new development workflows are adopted.
- Keep prompts provider-neutral. Add provider-specific instructions in separate adapter documents.
- Version material changes and record compatibility implications.

## Change history

- **0.1.0 – 2026-12-09:** Initial project lifecycle gates, intake checklist, reusable project/analysis/architecture/implementation/release prompts and Definition of Done.
