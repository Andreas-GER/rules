# Universal project template kit

**Version:** 0.1.0  
**Status:** Reusable working baseline  
**Language:** English source templates; translate project-facing documentation as needed.

This kit provides a provider-neutral starting point for new software projects. Copy only the files that fit the project. Replace every `[PLACEHOLDER]`, remove irrelevant sections, and record deliberate omissions. The kit complements—not replaces—the [universal software project standards](UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md) and [project kickoff and quality gates](PROJECT-KICKOFF-AND-QUALITY-GATES.md).

## 1. Recommended adoption

1. Start with `AGENTS.md` at the repository root. Keep it short enough that every agent can reliably follow it.
2. Create `docs/PROJECT-BRIEF.md` before implementation. Separate verified facts, assumptions, decisions and open questions.
3. Choose the **small** or **extended** directory layout below. Do not create empty folders just to match a diagram.
4. Add an ADR whenever a consequential decision is difficult or expensive to reverse.
5. Use feature/task and bug templates for traceable work; use the handoff template when changing agent, team or session.
6. Apply the security/privacy checklist before handling real user data, external integrations, public exposure or production deployment.
7. Tailor the Definition of Done and quality gates to the project's actual risk and delivery model.

## 2. Small starter layout

```text
project-root/
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── LICENSE                         # if applicable
├── .gitignore
├── .env.example                    # names/placeholders only; never secrets
├── docs/
│   ├── PROJECT-BRIEF.md
│   ├── REQUIREMENTS.md
│   ├── ARCHITECTURE.md
│   ├── SECURITY-PRIVACY.md
│   ├── decisions/
│   │   └── ADR-0001-example.md
│   └── handoffs/
└── src/                            # adapt to the selected stack
```

## 3. Extended layout (only when justified)

```text
project-root/
├── AGENTS.md
├── README.md
├── CHANGELOG.md
├── CONTRIBUTING.md
├── SECURITY.md
├── LICENSE
├── .env.example
├── .github/
│   ├── ISSUE_TEMPLATE/
│   └── PULL_REQUEST_TEMPLATE.md
├── docs/
│   ├── PROJECT-BRIEF.md
│   ├── PRODUCT/
│   ├── REQUIREMENTS/
│   ├── ARCHITECTURE/
│   │   └── decisions/
│   ├── UX/
│   ├── SECURITY-PRIVACY/
│   ├── OPERATIONS/
│   ├── TESTING/
│   ├── RELEASES/
│   └── handoffs/
├── src/
├── tests/
├── scripts/
├── infrastructure/                 # only if infrastructure-as-code exists
└── .[tooling]/                      # formatter, linter, CI and tool configuration
```

Use the naming conventions already established by the ecosystem where possible. Folder names are guidance, not a mandatory framework.

## 4. Template inventory

| Template | Copy to | When to use |
|---|---|---|
| [AGENTS](templates/AGENTS.template.md) | `AGENTS.md` | Every repository using AI agents |
| [Project brief](templates/PROJECT-BRIEF.template.md) | `docs/PROJECT-BRIEF.md` | Every project |
| [Requirements](templates/REQUIREMENTS.template.md) | `docs/REQUIREMENTS.md` | Any project with more than trivial scope |
| [ADR](templates/ADR.template.md) | `docs/decisions/ADR-NNNN-title.md` | Consequential architecture/product/operations decisions |
| [Feature/task](templates/FEATURE-TASK.template.md) | Issue tracker or task file | Planned change |
| [Bug report](templates/BUG-REPORT.template.md) | Issue tracker | Defect or unexpected behavior |
| [Pull request](templates/PULL-REQUEST.template.md) | `.github/PULL_REQUEST_TEMPLATE.md` | GitHub-based review |
| [Handoff](templates/HANDOFF.template.md) | `docs/handoffs/YYYY-MM-DD-topic.md` | Agent/team/session transfer |
| [Security & privacy](templates/SECURITY-PRIVACY-CHECKLIST.template.md) | `docs/SECURITY-PRIVACY.md` | Before real data, integrations and release |

## 5. Rules for adapting the kit

- Keep one authoritative copy of each policy. Link to it instead of maintaining contradictory duplicates.
- The root `AGENTS.md` is the entry point; add nested agent instructions only for genuinely different directories or risk boundaries.
- Keep secrets out of source, prompts, screenshots, logs, examples and issue reports. Use secret managers or environment injection.
- Mark sections `N/A` with a reason rather than silently deleting mandatory risk checks.
- Use explicit statuses: `PROPOSED`, `ACCEPTED`, `SUPERSEDED`, `REJECTED`; distinguish decisions from ideas.
- Prefer a modular monolith and the smallest viable toolchain unless measured requirements justify more complexity.
- English is the default source/fallback language unless the project owner chooses otherwise. Build localization in from the beginning where user-facing text exists.
- Do not claim a test, review, deployment or security control passed unless evidence exists.

## 6. Minimum project record

At minimum, a new project should be able to answer: What problem are we solving? For whom? What is explicitly out of scope? What data and risks exist? What is the chosen architecture and why? How is it built, tested, operated, backed up and recovered? Who owns decisions and approvals? What is the current verified state and next action?

## 7. Maintenance

Review the kit at least annually and after a significant security incident, delivery failure or major change in AI-agent capabilities. Version changes and record rationale in the repository changelog.

## 8. Adopting the central universal rules repository

For projects that adopt the centrally maintained standards, follow the [Project Rules Adoption and Synchronization guide](../adoption/PROJECT-RULES-ADOPTION-AND-SYNCHRONIZATION.md). The recommended approach is a pinned local snapshot, an immutable source commit in a lock manifest, a short root `AGENTS.md`, and a separate project overrides file. Do not overwrite an existing project's instructions or local changes during adoption or updates.
