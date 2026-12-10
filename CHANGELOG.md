# Changelog

All notable changes to this repository are recorded here.

## 2026-12-10 — Initial universal rules baseline

- Initialized the `rules` repository as the canonical, reusable home for cross-project AI and software-development instructions.
- Consolidated the provider-neutral governance, project lifecycle, software standards, AI-agent operating rules, prompt library, quality gates, project memory and knowledge-reuse architecture developed in ProjectOps.
- Imported reusable templates, JSON Schemas and the machine-readable knowledge catalogue.
- Imported cross-agent collaboration, agent communication, GitHub default-branch delivery, development/production branching and cost-aware CI policies.
- Added repository-level `AGENTS.md` and onboarding README.
- Excluded ProjectOps product requirements, roadmap/status, prototype implementation instructions, project-specific decisions and confidential records.
- Initial imported source: `Andreas-GER/ProjectOps-AI-Studio` and reusable governance from `Andreas-GER/ProjectOps`.

## 2026-12-10 — Project adoption and synchronization baseline

- Added a safe, pinned local-snapshot adoption model for new and existing project repositories.
- Added root AGENTS.md, lock manifest and local overrides templates.
- Documented immutable commit pinning, conflict handling, reviewable updates and safeguards against overwriting project instructions.
- Documented compatibility with manually synchronized Google AI Studio/GitHub workflows.
- Added a repeatable update checklist; automatic merging and direct writes to project default branches are explicitly disallowed.
- Added the local snapshot README template and indexed all adoption assets in the machine-readable knowledge catalogue.
- Preserved canonical directory paths in snapshots so relative references remain valid; excluded the root rules-repository AGENTS.md from nested copies.
- Updated the catalogue schema to explicitly permit the existing optional `updated_at` metadata field.
