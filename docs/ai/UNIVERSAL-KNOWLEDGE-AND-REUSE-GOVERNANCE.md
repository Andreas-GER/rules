# Universal knowledge and reuse governance

**Standard ID:** STD-KNOW-001  
**Version:** 0.1.0  
**Status:** Reusable working baseline  
**Applies to:** Multiple projects, products, repositories, teams and AI agents sharing standards, knowledge, templates, components or lessons learned.

## 1. Purpose

This standard governs how knowledge and reusable assets move between projects without losing provenance, creating hidden dependencies, leaking confidential information or overwriting local project decisions.

The goal is controlled reuse: discover once, validate, package, version, adopt explicitly, and maintain centrally. Reuse is not automatic authority. A shared document or component becomes binding for a project only when that project adopts it or its governance explicitly says so.

## 2. Knowledge classes

Classify reusable material before publishing or adopting it:

| Class | Examples | Default sharing |
|---|---|---|
| Universal standard | Security baseline, agent conduct, lifecycle rules | Share broadly; adoption/version explicit |
| Reusable method | Research workflow, test strategy, release checklist | Share broadly; tailor locally |
| Template/prompt | ADR, task prompt, handoff format | Copy and adapt; preserve source/version |
| Technical component | Library, module, API adapter, schema | Reuse only after compatibility/security review |
| Project knowledge | Product decisions, architecture, customer workflows | Project-local unless explicitly approved |
| Sensitive/restricted | Credentials, personal data, customer secrets, confidential commercial data | Never copy into shared knowledge; use approved restricted systems |

Do not label project-specific material universal merely because it may be useful elsewhere.

## 3. Source-of-truth model

1. Every shared asset MUST have one canonical source, a stable identifier and an accountable owner.
2. A project may maintain a local adopted copy or reference, but it MUST record the upstream source and version.
3. If an adopted asset is changed locally, record the divergence; do not imply that the local variant remains identical to upstream.
4. Avoid uncontrolled forks and duplicate canonical documents. Prefer a reference plus project-specific extension.
5. Where multiple sources disagree, use the project's approved governance and the master instruction-precedence rules; do not silently select the newest-looking copy.
6. GitHub repositories should be the durable source of truth for versioned project standards and software artifacts where GitHub is the approved platform.

## 4. Reusable asset record

Each material reusable asset SHOULD include:

- Stable ID and title.
- Asset class and scope.
- Owner/maintainer.
- Canonical repository/path or package reference.
- Version and status (draft, proposed, active, deprecated, retired).
- Supported consumers and compatibility constraints.
- License/usage rights where applicable.
- Security, privacy and data classification.
- Dependencies and known limitations.
- Adoption instructions and migration notes.
- Change history and review date.

For tiny low-risk prompts, a subset is sufficient. Code, schemas, security standards and cross-project policies require stronger metadata.

## 5. Lifecycle of shared knowledge

1. **Capture:** Record a reusable finding, rule, pattern or artifact with its origin and context.
2. **Classify:** Decide whether it is universal, reusable with conditions, project-local or restricted.
3. **Validate:** Check factual accuracy, evidence, applicability, licensing, security and privacy.
4. **Generalize:** Remove project/customer-specific assumptions; retain examples only when safe and clearly labeled.
5. **Publish:** Put the canonical asset in the designated shared repository/catalogue with owner, version and status.
6. **Discover:** Provide searchable metadata, tags, relationships and links; do not create copies just to improve discoverability.
7. **Adopt:** A consuming project records the exact asset version, scope, owner and any local tailoring.
8. **Update:** Notify or flag consumers when an adopted asset materially changes, is deprecated or becomes unsafe.
9. **Retire:** Mark obsolete assets clearly, provide replacements/migration notes and preserve history as policy permits.

AI agents MUST NOT publish a project finding as a universal rule without validation and authorized review.

## 6. Adoption and compatibility

- Adoption MUST be explicit for normative standards and material technical dependencies.
- Record the adopted version or immutable commit/tag, not only a floating latest URL, for critical assets.
- Define compatibility using clear ranges or contracts where applicable.
- Check dependency, runtime, license, security, data model and localization compatibility before reuse.
- Use adapters or translation layers when integration is justified; avoid forcing unrelated projects into identical architecture.
- Do not import an entire framework when a small, well-understood pattern is sufficient.
- A project MAY retain an older supported version temporarily, but must record risk, owner and upgrade plan.
- Breaking changes require migration guidance and a major version increment under the chosen versioning scheme.

## 7. Knowledge transfer between projects

A transfer package SHOULD contain:

1. What is being transferred and why it is reusable.
2. Source project and provenance.
3. Generalized description, assumptions and limits.
4. Exact source version/commit.
5. Dependencies and compatibility requirements.
6. Security/privacy/license review.
7. Adoption instructions and example usage.
8. Known risks and required local decisions.
9. Maintainer and support expectations.

Never transfer secrets, personal data, customer-specific content or proprietary material without an approved legal and security basis. Prefer synthetic examples and redacted evidence.

## 8. Shared components and modules

Before reusing code or components, assess:

- Functional fit and API stability.
- Ownership, maintenance and release cadence.
- Dependency footprint and transitive supply-chain risk.
- License and redistribution obligations.
- Data handling, permissions and tenant boundaries.
- Portability and vendor lock-in.
- Test coverage, observability and failure modes.
- Localization, accessibility and platform compatibility.
- Upgrade, rollback and deprecation strategy.

A shared component MUST have a clear contract and compatibility policy. Shared code is not automatically safer or cheaper than a small local implementation.

## 9. Cross-project change control

A proposed shared change MUST identify affected consumers, compatibility impact, migration needs and risk. Breaking or security-sensitive changes require explicit review. Do not silently change a shared standard in a way that invalidates a consuming project's approved requirements.

Use a deprecation window proportionate to impact. Provide:
- Deprecated version and replacement.
- Reason and effective date.
- Migration steps and compatibility notes.
- Security urgency where immediate action is required.
- Consumer status where known.

## 10. Discovery and organization

A shared catalogue SHOULD support:

- Full-text search.
- Filters by class, topic, owner, status, version and compatibility.
- Tags and relationships between standards, templates, prompts, components and projects.
- Links to canonical sources and adoption records.
- Last-reviewed and deprecation indicators.
- Duplicate/similar asset detection.

Search indexes and dashboards are discovery layers, not canonical sources. They must link back to authoritative assets.

## 11. AI-agent rules for cross-project reuse

Agents MUST:

1. Check whether a suitable approved asset already exists before inventing a new one.
2. Verify its canonical source, status, version and scope.
3. Check whether the target project has adopted it.
4. Explain material incompatibilities and local tailoring.
5. Never move restricted data or secrets between project contexts.
6. Preserve provenance and attribution.
7. Propose promotion of reusable findings; do not self-promote them to binding standards.
8. Record updates to adoption references when upgrading a shared asset.
9. Avoid creating duplicate or conflicting copies.
10. Report when reuse is not appropriate and why.

## 12. Governance metrics

Useful indicators include:
- Percentage of shared assets with owner, version and review date.
- Adoption counts and supported consumer versions.
- Duplicate/conflicting asset rate.
- Time to identify and adopt an approved asset.
- Breaking-change incidents and upgrade lag.
- Security/license findings in shared dependencies.
- Reuse outcomes (maintenance saved, defects avoided) where measurable.

Do not optimize for reuse counts alone; inappropriate reuse increases coupling.

## 13. Review checklist

- [ ] Correct knowledge class and sharing scope assigned.
- [ ] Canonical source, owner and version recorded.
- [ ] Evidence and provenance retained.
- [ ] Sensitive/customer-specific data removed or appropriately restricted.
- [ ] Licensing and security reviewed where relevant.
- [ ] Compatibility and dependencies checked.
- [ ] Adoption is explicit and versioned.
- [ ] Local deviations are documented.
- [ ] Consumers can discover updates and deprecations.
- [ ] Retirement or migration path exists.

## 14. Limitations

This standard does not grant rights to share intellectual property, personal data or confidential information. Applicable contracts, licenses, privacy rules, security policies and project governance remain controlling.


## 15. Canonical record model

For structured registries, adopt the [Universal project knowledge model](UNIVERSAL-PROJECT-KNOWLEDGE-MODEL.md) and validate records against its [JSON Schema](../../schemas/project-knowledge-record.schema.json). The model defines stable identity, scope, ownership, provenance, evidence, confidence, verification, sensitivity, validity, relationships, explicit consumer adoption and conflict handling. A schema-valid record is not automatically true, current, authorized or safe to share.


## 12. Catalogue and discovery

Use the [Universal knowledge catalogue specification](UNIVERSAL-KNOWLEDGE-CATALOGUE-SPECIFICATION.md) for controlled metadata, search, indexing, access-aware discovery and freshness. The curated [catalogue manifest](../../catalogue/knowledge-catalogue.json) is a discovery layer only; canonical source files remain authoritative. Validate changes against [knowledge-catalogue.schema.json](../../schemas/knowledge-catalogue.schema.json). Catalogue presence does not mean a consuming project has adopted the asset.


## Project memory and context

Use [Universal AI project memory and context architecture](UNIVERSAL-AI-PROJECT-MEMORY-AND-CONTEXT-ARCHITECTURE.md) for memory layers, retrieval, context packages, provider adapters and controlled writeback. A memory candidate is not a published reusable asset; promotion still follows the classification, validation and owner-review gates in this standard.
