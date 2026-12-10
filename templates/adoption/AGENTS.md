# Project instructions — [PROJECT NAME]

**Purpose:** [ONE-SENTENCE PURPOSE]  
**Owner:** [OWNER / ROLE]  
**Last reviewed:** [YYYY-MM-DD]

## Instruction hierarchy and universal baseline

This repository adopts the provider-neutral standards maintained at:
https://github.com/Andreas-GER/rules

The project's pinned local snapshot is in `docs/project-rules/UNIVERSAL/`, with the original source directory structure preserved. Its exact source revision and copied file inventory are recorded in `docs/project-rules/PROJECT-RULES-LOCK.json`. Project-specific additions and approved exceptions are recorded in `docs/project-rules/OVERRIDES.md`.

Before material work, read:
1. This file and the project README.
2. `docs/project-rules/README.md` (if present) and relevant files in `docs/project-rules/UNIVERSAL/`.
3. `docs/project-rules/OVERRIDES.md`.
4. The project brief, requirements, accepted ADRs, security/privacy rules and current task.
5. Relevant code, tests, current branch and working-tree state.

Universal rules are the default baseline. Project rules may add stricter requirements. They must not silently weaken universal security, privacy, integrity, safety or quality controls. Resolve material conflicts explicitly and record authorized exceptions.

## Project-specific context

- Users and problem: [FILL IN]
- Supported platforms: [FILL IN]
- Technology stack: [FILL IN OR NOT YET DECIDED]
- Data classification and privacy constraints: [FILL IN]
- Environments and deployment model: [FILL IN]
- Source of truth: [FILL IN]
- Explicit non-goals and constraints: [FILL IN]

## Working contract

- Inspect the actual repository and current state before changing files.
- Separate verified facts, assumptions, proposals and unknowns.
- Work autonomously within the task scope and granted permissions; ask only for material unresolved decisions.
- Preserve existing work. Make small, reviewable changes.
- Never invent tests, approvals, commits, deployments or results.
- Protect secrets and sensitive data; use least privilege and secure defaults.
- Update relevant requirements, decisions, documentation, tests and handoff records.
- Follow the repository's actual default branch and approved pull-request process.
- Do not deploy, publish, perform destructive operations, change access or incur material cost without required approval.

## Completion report

Report status, changed files, branch/commit/PR links when verified, checks actually run and exact outcomes, known limitations, open risks and next steps.

## Project-specific instructions

[ADD PROJECT-SPECIFIC RULES OR LINKS]
