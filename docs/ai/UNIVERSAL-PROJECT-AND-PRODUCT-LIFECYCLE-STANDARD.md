# Universal project and product lifecycle standard

**Standard ID:** STD-SWP-006  
**Version:** 0.1.0  
**Status:** Reusable working baseline  
**Applies to:** Software products, internal tools, services, integrations, prototypes, projects and AI-assisted delivery across providers and technologies.  
**Related standards:** [Universal software project standards](UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md), [Kickoff and quality gates](PROJECT-KICKOFF-AND-QUALITY-GATES.md), [Quality and acceptance catalogue](UNIVERSAL-SOFTWARE-QUALITY-AND-ACCEPTANCE-CATALOGUE.md), [AI agent operating rules](UNIVERSAL-AI-AGENT-OPERATING-RULES.md), [AI agent evaluation framework](UNIVERSAL-AI-AGENT-EVALUATION-FRAMEWORK.md).

## 1. Purpose and scope

This standard defines a proportionate lifecycle for taking an idea into a delivered and maintained outcome, then changing, transferring or retiring it responsibly. It applies whether work is performed by one person, a team, external suppliers or AI agents.

A **project** is a time-bounded effort to create or change an outcome. A **product or service** is an outcome that may continue to be operated, improved and supported after the project closes. A project may create a product, improve an existing product, deliver a one-off internal outcome, or conclude without implementation.

The lifecycle is a decision framework, not a mandatory bureaucracy. Scale evidence, ceremonies and approvals to risk, complexity, cost, duration, reversibility and impact. Do not remove essential security, privacy, legal, safety or data-integrity controls merely because a project is small.

## 2. Governing principles

1. **Outcome-led:** Start with a problem, target users and measurable intended outcome—not a predetermined technology.
2. **Evidence-led:** Separate verified facts, assumptions, hypotheses, decisions and unknowns.
3. **Stage-appropriate commitment:** Increase spend, scope and irreversibility only as uncertainty is reduced.
4. **Named accountability:** Every material decision, deliverable and operational responsibility has an identifiable owner.
5. **Risk-proportionate governance:** Apply the lightest process that adequately controls the real risk.
6. **Continuous quality:** Security, privacy, accessibility, localization, testing and operations are considered from the beginning.
7. **Traceability:** Link needs to requirements, decisions, implementation, tests, releases and operational outcomes.
8. **No false progress:** A phase is complete only when its exit criteria and evidence are met.
9. **Change is expected:** Reassess scope, risk, assumptions and architecture when material facts change.
10. **Responsible closure:** No product or service is abandoned without addressing users, data, dependencies, access and records.

## 3. Lifecycle overview

| Stage | Objective | Typical gate/output |
|---|---|---|
| L0 – Idea and intake | Capture the problem and sponsor intent | Intake record; proceed, hold or reject |
| L1 – Discovery and validation | Understand users, context, constraints and evidence | Validated problem, assumptions and opportunity decision |
| L2 – Feasibility and business case | Test technical, operational, legal and economic viability | Options, risks, rough cost/benefit and go/no-go |
| L3 – Definition and planning | Agree scope, outcomes, requirements and delivery approach | Approved brief, MVP, backlog, plan and owners |
| L4 – Architecture and foundation | Establish proportionate design and safe delivery foundations | Architecture decisions, threat/privacy analysis, working baseline |
| L5 – Build and integration | Deliver increments with continuous verification | Reviewed changes, tests, documentation and demos |
| L6 – Verification and acceptance | Demonstrate fitness for intended use | Acceptance report and resolved/deferred findings |
| L7 – Release and transition | Authorize and safely introduce the outcome | Release decision, rollback plan and operational handover |
| L8 – Operate and improve | Maintain service quality and learn from use | Monitoring, support, incidents, feedback and improvement backlog |
| L9 – Change, transfer or retirement | Evolve ownership or end the service safely | Approved change/transfer/retirement record |

Stages may overlap or repeat. A small low-risk task may combine several stages in one short record. High-risk or regulated work may require independent approvals and more formal evidence.

## 4. Decision gates

Each gate has one of four outcomes: **PROCEED**, **PROCEED WITH CONDITIONS**, **HOLD**, or **STOP**. Record the decision, decision-maker, date, evidence, conditions and next review point.

### L0 – Idea and intake

Minimum questions:
- What problem or opportunity is being addressed?
- Who experiences it, and how is it handled today?
- What outcome would make the effort worthwhile?
- Who is requesting/sponsoring it and who can make decisions?
- What is known about scope, constraints, urgency and dependencies?
- Could it involve personal, confidential, regulated or safety-relevant data?

Exit: an intake record exists, a responsible owner is named, and the next discovery step is proportionate. An idea may be rejected or parked with rationale.

### L1 – Discovery and validation

Activities may include user interviews, workflow observation, competitor/research review, data inspection, prototype experiments and assumption testing.

Required outputs, scaled to need:
- Problem statement and target users.
- Current workflow and alternatives.
- Evidence log with source/date and confidence.
- Assumption and hypothesis register.
- User needs, constraints and success measures.
- Open questions and validation plan.

Exit: there is sufficient evidence to decide whether the problem is real and worth addressing. Do not present an untested hypothesis as user validation.

### L2 – Feasibility and business case

Evaluate, as applicable:
- Technical feasibility, integration and migration complexity.
- Security, privacy, legal, licensing, accessibility and safety constraints.
- Hosting, operations, support, skills and supplier dependencies.
- Initial and ongoing cost, funding, affordability and economic assumptions.
- Build, buy, integrate, reuse or do nothing alternatives.
- Exit strategy, portability and vendor lock-in.

Outputs: options comparison, key risks, rough effort/cost ranges with assumptions, recommended option and explicit uncertainties.

Exit: an authorized sponsor accepts the proposed direction and its known risks, or the work is held/stopped.

### L3 – Definition and planning

Define:
- Product/project brief, objectives and measurable success criteria.
- Scope, non-goals, MVP and phased roadmap.
- Functional and non-functional requirements with acceptance criteria.
- Users, roles, data classification and access needs.
- Architecture constraints, integrations and dependencies.
- Delivery milestones, responsibilities, budget/resource limits and change control.
- Quality/risk profile and required reviews.
- Support, ownership and intended operating model.

Exit: scope and priorities are understood, work is decomposed into actionable items, and accountable owners approve the plan. Avoid false precision in estimates.

### L4 – Architecture and foundation

Before substantial implementation:
- Choose a proportionate architecture and document material decisions (ADR).
- Define module boundaries, interfaces, data ownership and integration contracts.
- Establish identity, authorization, secrets, environments and configuration approach.
- Define data lifecycle, backup/recovery and migration strategy where relevant.
- Plan internationalization/localization and accessibility from the beginning.
- Establish repository conventions, CI/test approach, observability and release controls.
- Identify threat scenarios, privacy risks and compliance obligations.
- Create a working, reproducible development baseline.

Exit: the design is sufficiently understood to implement safely; unresolved risks have owners and explicit disposition. Architecture is not frozen: revise decisions when evidence changes.

### L5 – Build and integration

Delivery rules:
- Work in small, reviewable increments linked to requirements/issues.
- Preserve accepted behavior and avoid unrelated refactoring.
- Use peer/independent review proportionate to risk.
- Add/update automated tests and documentation with the change.
- Validate API, data, security and integration contracts.
- Keep dependencies maintained and justify additions.
- Record deviations, technical debt and unresolved findings.
- Demonstrate increments and obtain feedback early.

Exit: planned scope is implemented or explicitly descoped, and each change has review and verification evidence. A merge is not proof of product acceptance.

### L6 – Verification and acceptance

Verify against agreed requirements and the [Quality and Acceptance Catalogue](UNIVERSAL-SOFTWARE-QUALITY-AND-ACCEPTANCE-CATALOGUE.md):
- Functional and non-functional acceptance criteria.
- Regression, integration, migration and compatibility checks.
- Security/privacy controls and negative tests.
- Accessibility, localization and supported environment coverage.
- Performance, resilience, backup/restore and operational readiness where applicable.
- User acceptance and known limitations.

Exit: mandatory criteria pass, critical/high findings are handled according to the risk policy, residual risks are documented, and the authorized acceptor records the decision. NOT TESTED and BLOCKED are never treated as PASS.

### L7 – Release and transition

Before release:
- Confirm version, release notes, deployment/configuration steps and dependencies.
- Confirm data migration, backup, rollback and recovery plan.
- Confirm monitoring, alerting, support route and incident ownership.
- Confirm access, secrets, licenses and operational documentation.
- Prepare user/customer communication and training where needed.
- Confirm approvals and release window.
- Define post-release validation and rollback triggers.

Release decision: GO, CONDITIONAL GO or NO-GO, recorded by the authorized owner. AI agents may prepare evidence and recommendations but MUST NOT self-authorize production release unless an explicit approved policy grants that authority.

Transition includes a named service owner, technical owner, support contacts, runbooks, known issues, access transfer and outstanding work.

### L8 – Operate and improve

Operate the product/service with:
- Service objectives and measurable health indicators appropriate to impact.
- Monitoring, logs, alerts and privacy-aware telemetry.
- Incident, problem, change and vulnerability handling.
- Backup verification and recovery exercises where needed.
- Dependency, certificate, key and access lifecycle management.
- User feedback, adoption and outcome measurement.
- Capacity, performance, cost and reliability reviews.
- Maintained documentation, support and onboarding.

Review operational risk and lifecycle status periodically. A product without an owner, support plan or maintained dependencies is not sustainably operated.

### L9 – Change, transfer or retirement

For material changes, repeat the affected discovery, feasibility, planning, architecture and acceptance gates. Record compatibility, migration, communication and rollback implications.

For ownership transfer:
- Identify outgoing/incoming accountable owners and effective date.
- Transfer approved documentation, assets, access and operational knowledge securely.
- Revoke unnecessary former access and verify new ownership.
- Record unresolved risks, incidents, contracts and commitments.
- Obtain explicit acceptance from the receiving owner.

For retirement:
- Approve retirement and communicate dates/impact to affected users.
- Inventory users, integrations, data, contracts, licenses and dependencies.
- Plan export/portability, retention, deletion and legal holds.
- Disable access and credentials safely; remove integrations and infrastructure in controlled order.
- Preserve required records and evidence; verify deletion where required.
- Update catalogs, links, monitoring, billing and support instructions.
- Record final status, residual obligations and accountable custodian.

## 5. Roles and decision rights

Roles may be combined in small projects, but accountability must remain explicit.

| Role | Primary accountability |
|---|---|
| Sponsor / business owner | Business purpose, funding/resources, priority and business risk decisions |
| Product owner | User outcomes, scope, backlog priorities and product acceptance |
| Project/delivery lead | Coordination, milestones, dependencies, status and escalation |
| Technical owner / architect | Technical integrity, architecture, maintainability and technical risk |
| Security/privacy/legal specialists | Specialist assessment and approval within delegated authority |
| Developers / delivery team | Implementation, review, tests and technical documentation |
| Service/operations owner | Production readiness, service health, support, recovery and operational change |
| Independent reviewer / QA | Objective verification and findings |
| AI agent | Authorized analysis and execution, evidence capture, documentation and handoff; no assumed organizational authority |

A single person may hold multiple roles. For material projects, name a primary and backup for key operational responsibilities.

### 5.1 Reserved decisions

Unless explicitly delegated by an approved policy, human/authorized organizational owners retain decisions on:
- Funding, material spending and contractual/legal commitments.
- Product scope changes with material business impact.
- Acceptance of material residual risk.
- Access grants, secrets, security exceptions and sensitive data disclosure.
- Production deployment, release authorization and rollback decisions.
- Public/customer communication with legal or reputational impact.
- Data retention/deletion exceptions and service retirement.

An AI agent MUST distinguish recommendation, preparation and execution authority. Tool access alone is not authorization.

## 6. Required lifecycle records

Use a lightweight record for small efforts and linked documents for larger work. The minimum project record should contain:

- Stable project/product identifier, name, status and lifecycle stage.
- Problem, intended users, objectives and success measures.
- Sponsor, product owner, technical owner and service owner (as applicable).
- Scope, non-goals, constraints and risk profile.
- Requirements/backlog and acceptance criteria.
- Key assumptions, dependencies and decisions.
- Architecture and security/privacy records proportionate to risk.
- Milestones, releases and change history.
- Test/acceptance evidence and known limitations.
- Operational/support/backup/recovery information where applicable.
- Open risks, technical debt and next actions.
- Current owner, last review date and next review date.

Store authoritative records in an agreed source of truth. Link rather than duplicate content across tools. Protect confidential information and do not store credentials in project documentation.

## 7. Status model and reporting

Use a small, unambiguous status vocabulary. Suggested project states:

- **PROPOSED:** Captured but not yet approved for discovery.
- **DISCOVERY:** Problem and context being validated.
- **PLANNED:** Direction and initial scope approved.
- **IN PROGRESS:** Authorized delivery work underway.
- **ON HOLD:** Temporarily paused with reason, owner and review date.
- **AT RISK:** Outcome, date, cost, quality or compliance is threatened.
- **ACCEPTANCE:** Verification/user acceptance in progress.
- **RELEASED / OPERATING:** In intended use with an accountable service owner.
- **TRANSITIONING:** Ownership or operating model being transferred.
- **RETIRING:** Controlled shutdown underway.
- **CLOSED:** Project work closed; any continuing product has an operating owner.
- **CANCELLED:** Stopped before completion with reason and record.

Do not use a status as a substitute for evidence. Report progress against outcomes, milestones, risks, decisions and verified deliverables—not activity counts alone.

## 8. Change control and re-planning

Reassess the plan when there is a material change to:
- User/problem evidence or expected value.
- Scope, acceptance criteria, budget, schedule or resources.
- Data types, threat exposure, legal obligations or user population.
- Architecture, providers, integrations or hosting.
- Operational ownership, support needs or service criticality.
- Dependencies, vendor availability or technology lifecycle.

Record the change, impact analysis, options, decision owner, approvals and updates to affected records. Small reversible changes may follow lightweight team-level control; material scope/risk changes require the designated owner.

## 9. Metrics and learning

Select a small set of outcome and flow measures appropriate to the project. Examples:
- User outcome/adoption and task success.
- Requirement/acceptance coverage and escaped defects.
- Lead time, cycle time and blocked time.
- Reliability, incident impact and recovery performance.
- Cost to build and operate, compared with assumptions.
- Support burden, accessibility and localization defects.
- Delivery predictability, interpreted with context.

Avoid vanity metrics and targets that reward gaming (for example, lines of code, number of tickets closed or raw agent tool calls). Review outcomes after release and feed learning into the backlog and standards.

## 10. Tailoring by scale and risk

| Context | Lightweight minimum | Additional controls when justified |
|---|---|---|
| Personal experiment/script | Intake note, purpose, run instructions, basic checks, data caution | Packaging, security review, backup, support |
| Prototype/MVP | Problem evidence, scope, architecture note, test plan, demo feedback | Threat model, migration, usability research |
| Internal business application | Named owner, requirements, access/data review, acceptance, support plan | Formal change management, audit, recovery tests |
| Public web/mobile product | Product brief, UX/accessibility/i18n, security, compatibility and release checks | Penetration testing, formal SLOs, privacy/legal review |
| Multi-tenant SaaS | Tenant/data boundaries, authorization, operations, billing/support and release governance | Independent security assessment, resilience and compliance audits |
| Safety-critical/regulated | Domain-specific lifecycle, traceability, independent verification and formal approvals | Applicable statutory/industry standards; specialist assurance |

This table is a starting point, not a substitute for legal or domain-specific obligations.

## 11. Reusable lifecycle gate record

```text
Project/product:
Identifier:
Stage and gate:
Date:
Decision: PROCEED / PROCEED WITH CONDITIONS / HOLD / STOP

Purpose and intended outcome:
Evidence reviewed:
Deliverables and acceptance criteria:
Risks and unresolved issues:
Assumptions and dependencies:
Conditions/actions (owner + due date):
Impact on scope, cost, schedule and operations:
Decision-maker and authority:
Next review/gate:
Links to source records:
```

## 12. Lifecycle review prompt

```text
Review [PROJECT / PRODUCT] against the Universal Project and Product Lifecycle
Standard. First inspect the authoritative project records and actual current
state. Do not invent progress, approvals, tests, owners or evidence.

Identify the current lifecycle stage and gate. For each applicable exit
criterion, report PASS, FAIL, NOT TESTED, BLOCKED or N/A with evidence.
Separate facts, assumptions, risks, decisions and open questions.

Recommend PROCEED, PROCEED WITH CONDITIONS, HOLD or STOP, explaining why.
Identify missing accountable owners, records, approvals, operational controls
and transition/retirement obligations. Do not make reserved decisions or
perform release, deployment, deletion, spending or access changes.

Return a concise gate report, prioritized actions with owners where known,
and the next decision required.
```

## 13. Maintenance

Review this standard at least annually and after material changes in delivery practice, security/privacy obligations or organizational governance. Keep the baseline provider-neutral and update related templates/prompts when lifecycle gates or required records change.
