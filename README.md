# Universal Project Rules

This repository is the canonical, provider-neutral source of reusable instructions, governance, engineering standards, AI-agent operating rules, project lifecycle practices, quality gates, templates and machine-readable knowledge assets for current and future projects.

## Authority and adoption

- Start every new project by reading `AGENTS.md` and [Master Quick Start](docs/ai/MASTER-QUICK-START-INSTRUCTIONS.md).
- Treat [Master Governance](docs/ai/MASTER-GOVERNANCE-FOR-AI-ASSISTED-SOFTWARE-PROJECTS.md) as the rule hierarchy and adoption contract.
- The universal standards in this repository are defaults. A project may add stricter or domain-specific rules, but must document explicit exceptions and must not silently weaken security, privacy, integrity or quality requirements.
- Project-specific repositories remain the system of record for their own requirements, decisions, status, implementation and release evidence.
- Reusable knowledge is proposed, reviewed, classified and versioned here; do not copy project-specific secrets, personal data or confidential material into this public repository.

## Start here

| Need | Canonical document |
|---|---|
| Fast project onboarding | [Master Quick Start](docs/ai/MASTER-QUICK-START-INSTRUCTIONS.md) |
| Rule hierarchy and adoption | [Master Governance](docs/ai/MASTER-GOVERNANCE-FOR-AI-ASSISTED-SOFTWARE-PROJECTS.md) |
| Agent behavior and autonomy | [Universal AI Agent Operating Rules](docs/ai/UNIVERSAL-AI-AGENT-OPERATING-RULES.md) |
| Software engineering baseline | [Universal Software Project Standards](docs/ai/UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md) |
| Lifecycle and delivery | [Project and Product Lifecycle](docs/ai/UNIVERSAL-PROJECT-AND-PRODUCT-LIFECYCLE-STANDARD.md) |
| Project kickoff and gates | [Project Kickoff and Quality Gates](docs/ai/PROJECT-KICKOFF-AND-QUALITY-GATES.md) |
| Quality and acceptance | [Software Quality and Acceptance Catalogue](docs/ai/UNIVERSAL-SOFTWARE-QUALITY-AND-ACCEPTANCE-CATALOGUE.md) |
| Prompts | [Universal AI Prompt Library](docs/ai/UNIVERSAL-AI-PROMPT-LIBRARY.md) |
| Templates | [Project Template Kit](docs/ai/UNIVERSAL-PROJECT-TEMPLATE-KIT.md) |
| Shared knowledge | [Knowledge and Reuse Governance](docs/ai/UNIVERSAL-KNOWLEDGE-AND-REUSE-GOVERNANCE.md) |
| Project memory | [Project Memory and Context Architecture](docs/ai/UNIVERSAL-AI-PROJECT-MEMORY-AND-CONTEXT-ARCHITECTURE.md) |
| Agent communication | [Agent Communication and Coordination Framework](docs/governance/AGENT-COMMUNICATION-AND-COORDINATION-FRAMEWORK.md) |
| GitHub delivery | [Default Branch Delivery and Merge Policy](docs/governance/GITHUB-DEFAULT-BRANCH-DELIVERY-AND-MERGE-POLICY.md) |
| Google AI Studio | [AI Studio GitHub Workflow](docs/ai/GOOGLE-AI-STUDIO-GITHUB-WORKFLOW.md) |

## Repository map

- `AGENTS.md` — instructions for every contributor and AI agent working in this repository.
- `docs/ai/` — universal rules, lifecycle, prompts, knowledge governance and reusable templates.
- `docs/governance/` — collaboration, branch/merge and agent coordination policies.
- `docs/architecture/` — provider-neutral agent governance and execution boundaries.
- `docs/testing/` — cost-aware CI policy.
- `schemas/` and `docs/governance/schemas/` — JSON Schemas.
- `catalogue/` — machine-readable index of reusable assets.

## Language and internationalization baseline

Projects should be designed for internationalization from the beginning. English is the required default and fallback language unless a project explicitly specifies otherwise. Initial language priorities include German, French, Spanish and Italian; projects should select further languages according to target markets and user needs. See the universal standards for technical i18n/l10n requirements.

## Contribution and change control

- Propose material changes through a feature branch and pull request into the repository's actual current default branch.
- Never assume the default branch is permanently named `main`; discover it from GitHub repository metadata.
- Review linked references, schemas, examples and the knowledge catalogue whenever a canonical rule changes.
- Preserve history: supersede decisions and rules explicitly instead of silently erasing rationale.
- Verify every claimed test, merge, deployment and repository state.

## Provenance

The initial baseline consolidates the reusable, cross-project standards developed in ProjectOps and ProjectOps AI Studio. Product-specific ProjectOps requirements, roadmap/status records, prototype implementation details and confidential material are intentionally excluded.

## Adopting these rules in another project

- **Recommended adoption and update process:** [Project Rules Adoption and Synchronization](docs/adoption/PROJECT-RULES-ADOPTION-AND-SYNCHRONIZATION.md)
- **Update checklist:** [Project Rules Update Checklist](docs/adoption/PROJECT-RULES-UPDATE-CHECKLIST.md)
- **Root agent instructions:** [Adoption AGENTS.md template](templates/adoption/AGENTS.md)
- **Pinned source revision:** [Lock manifest template](templates/adoption/PROJECT-RULES-LOCK.template.json) · [Lock manifest JSON Schema](schemas/project-rules-lock.schema.json)
- **Project-specific additions and exceptions:** [Overrides template](templates/adoption/OVERRIDES.template.md)
- **Local snapshot README:** [README template](templates/adoption/PROJECT-RULES-README.template.md)
- **Bootstrap/update CLI:** [sync-project-rules.py](scripts/sync-project-rules.py)
- **CLI unit tests:** [test_sync_project_rules.py](tests/test_sync_project_rules.py)

Use a pinned local snapshot for projects that need agents to work reliably offline. Never overwrite an existing project's root instructions or local modifications during an update. See the adoption guide for the full process.


### Explicit mapped adoption (opt-in)

The synchronizer's default remains the pinned snapshot layout. To keep canonical documents at established project paths, create a UTF-8 JSON mapping file:

```json
{
  "version": 1,
  "mappings": {
    "docs/ai/UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md": "docs/engineering/UNIVERSAL-SOFTWARE-PROJECT-STANDARDS.md"
  }
}
```

Run `python scripts/sync-project-rules.py --mapping-file project-rules-map.json` for check-only output, then add `--apply` only after reviewing the plan. The mapped lock records the mapping-file path and hash plus each source/local path and content hash. Existing divergent files and post-adoption local edits are conflicts; stale files are retained. The feature is merged into the current default branch. Its automated tests and lock-schema compatibility checks passed on Python 3.10, 3.11 and 3.12 (CI run #48630819153). The mapping mode remains opt-in; the default snapshot mode is unchanged.
