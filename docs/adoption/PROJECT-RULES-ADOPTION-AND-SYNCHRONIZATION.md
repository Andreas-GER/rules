# Project rules adoption and synchronization

**Status:** Recommended implementation standard  
**Applies to:** New and existing repositories adopting `Andreas-GER/rules`  
**Canonical source:** https://github.com/Andreas-GER/rules

## 1. Purpose

Define a safe, repeatable way to apply the universal standards to projects without creating competing sources of truth, overwriting project instructions or forcing every AI tool to access a remote repository.

## 2. Recommended model: pinned local snapshot

Use a versioned local snapshot of the applicable universal documents inside each project, with a lock manifest recording the exact source commit.

Recommended layout:

```text
project-root/
├── AGENTS.md
├── docs/
│   ├── project-rules/
│   │   ├── README.md
│   │   ├── PROJECT-RULES-LOCK.json
│   │   ├── UNIVERSAL/       # copied canonical standards; do not edit locally
│   │   └── OVERRIDES.md     # project-specific additions and approved exceptions
│   └── ...
└── ...
```

The exact folder name may be adapted to an existing project convention, but the lock manifest and separation between universal rules and local overrides MUST remain clear.

Why this is the default:
- AI agents can read the rules from the checked-out project without requiring network access.
- Every project has a reproducible, reviewable version of the rules it adopted.
- A project update is a normal diff and pull request, not an invisible remote dependency.
- Project-specific instructions remain local and are not overwritten by updates.
- The canonical repository remains the source of truth for universal content.

## 3. Alternative adoption modes

| Mode | Use when | Trade-off |
|---|---|---|
| Pinned local snapshot | Default for most projects | Small amount of duplicated documentation, but reproducible and agent-readable |
| Git submodule/subtree | Teams already operate these reliably | More Git workflow complexity; tool compatibility must be verified |
| Remote links only | Reference-only or low-risk projects | Agents may lack network access; content/version can drift |
| Full fork | Organization needs independent governance | Creates a separate rule authority and ongoing merge burden |

Do not choose remote links only as the sole source of binding instructions for an implementation project unless the execution environment reliably retrieves and verifies the pinned version.

## 4. Root AGENTS.md integration

The root `AGENTS.md` is the project entry point. It MUST:
1. Preserve existing project-specific instructions.
2. Identify the adopted universal rules source and pinned version.
3. Link to the local snapshot and local overrides.
4. State that universal baseline rules apply unless a documented, authorized exception exists.
5. Tell agents to inspect the actual project state and follow the project's own security/approval boundaries.

For an existing repository, never replace its `AGENTS.md` wholesale. Review it, merge the adoption section into the existing instructions, resolve conflicts explicitly and preserve all valid project constraints. If there is no `AGENTS.md`, create one from the supplied template and fill in project facts; do not leave placeholders as if they were real instructions.

## 5. Universal content versus project overrides

- Files in `UNIVERSAL/` are managed copies of canonical files. Preserve the source directory structure under this folder so relative links continue to work. Do not edit them to solve a project-specific need.
- Put local additions in `OVERRIDES.md` or separate project-specific instruction files.
- A project may strengthen universal requirements or add domain-specific controls.
- A project MUST NOT silently weaken a universal security, privacy, integrity, safety or quality requirement.
- A material exception must identify the source rule, rationale, risk, compensating controls, approver and review/expiry date.
- Project-specific requirements, architecture decisions, backlog, status, code and release evidence remain authoritative in the project repository.

## 6. Version pinning and lock manifest

Every adopted snapshot MUST record:
- canonical repository URL;
- immutable source commit SHA (not only a moving branch name);
- source default branch name as observed at adoption/update time;
- adoption/update timestamp in UTC;
- list of copied canonical paths;
- optional content hashes for integrity verification.

The default branch can change name. Discover it from repository metadata at each update; never hardcode `main` as a permanent assumption. Resolve the current default branch to a commit SHA and copy from that immutable SHA.

Copy the canonical README and the relevant source folders with their original directory structure; do not flatten filenames. Populate the lock manifest with the exact copied-file inventory and SHA-256 hashes. Exclude the canonical repository's root `AGENTS.md` from the nested snapshot because its relative links assume the rules repository root; use the project-specific adoption template for the project's root `AGENTS.md`.

Validate completed lock manifests against the [Project Rules Lock Manifest JSON Schema](../../schemas/project-rules-lock.schema.json). The lock file is evidence of what the project adopted, not an assertion that it is current. Do not silently advance it.

## 7. Update workflow

1. Read the project's current `AGENTS.md`, lock file, overrides, working tree and relevant decisions.
2. Read the current default branch metadata of the canonical rules repository and resolve its latest commit SHA.
3. Compare the currently pinned snapshot with the proposed version.
4. Generate a reviewable diff; identify changed, added, removed and renamed files.
5. Check whether any project-local modifications exist in the managed universal snapshot. Stop and reconcile them; do not overwrite local edits.
6. Review impacts on project instructions, security, architecture, tool compatibility and accepted decisions.
7. Update the snapshot and lock file together on a feature branch.
8. Update the root `AGENTS.md` references only if paths or adoption scope changed.
9. Run relevant link, schema and consistency checks.
10. Submit a pull request. Merge through the project's approved GitHub process.

Do not automatically merge universal-rule updates into production projects. A future central release workflow may prepare update PRs, but must not bypass project review.

## 8. New project bootstrap

For a new project:
1. Create the project repository and establish its owner, purpose, scope, source of truth and risk profile.
2. Copy the applicable universal files at a specific commit.
3. Add the lock manifest and overrides file.
4. Create root `AGENTS.md` from [the adoption template](../../templates/adoption/AGENTS.md).
5. Fill in project-specific facts and approval boundaries.
6. Add project README, brief, requirements and initial quality/security records proportionate to risk.
7. Commit the baseline and verify the resulting repository state.

## 9. Existing project migration

Migrate one repository at a time:
1. Inventory all existing instruction files (including `AGENTS.md`, `GEMINI.md`, `CLAUDE.md`, `.github/copilot-instructions.md` and tool-specific equivalents).
2. Identify duplicates, conflicts, project-specific rules and obsolete instructions.
3. Preserve existing constraints and decision history.
4. Add the compact universal adoption section to the root instruction file and link the local snapshot.
5. Create the lock manifest and overrides record.
6. Validate with the project's normal AI workflow before considering migration complete.

Do not mass-edit all repositories in one unreviewed operation.

## 10. AI Studio and manual GitHub synchronization

Where Google AI Studio is manually synchronized bidirectionally with GitHub:
- The user-controlled sync remains the synchronization mechanism.
- The GitHub repository's actual current default branch is the authoritative Git branch target; do not assume a permanent branch name.
- Before a sync, establish whether AI Studio or GitHub contains the newest accepted work and inspect conflicts.
- Never overwrite a newer AI Studio change with an older GitHub snapshot, or vice versa.
- Do not claim that a manual sync occurred unless the user or a tool confirms it.
- Keep universal-rule adoption/update commits reviewable in GitHub; then let the user perform the required manual AI Studio sync.

## 11. Security and operational safeguards

- Never copy secrets, credentials, personal data, customer data or project-confidential material into the public rules repository.
- Do not grant the rules repository write access to every project merely to distribute standards.
- Prefer read-only retrieval of public canonical content.
- Any future update automation must pin source revisions, produce diffs, detect local modifications and open reviewable PRs; it must not force-push, directly commit to project default branches or auto-merge.
- Validate links and JSON schemas; report checks that were not run as NOT RUN.


## 12. Optional bootstrap/update CLI

The repository provides [`scripts/sync-project-rules.py`](../../scripts/sync-project-rules.py) for repeatable local installation and updates. It requires Python 3.10+ and network access to the public GitHub repository.

Run from the project directory:

```powershell
# Check the current project snapshot; this is read-only.
# When using a separate checkout of the rules repository:
python <PATH-TO-RULES-CHECKOUT>/scripts/sync-project-rules.py --project-root .

# When using the updater included in an adopted project snapshot:
python docs/project-rules/UNIVERSAL/scripts/sync-project-rules.py --project-root .

# Apply the proposed snapshot only after reviewing the check output:
python docs/project-rules/UNIVERSAL/scripts/sync-project-rules.py --project-root . --apply
```

The script discovers the rules repository's actual default branch, resolves it to an immutable commit SHA, downloads the selected source folders while preserving directory structure, and writes the lock manifest with SHA-256 hashes. It creates `AGENTS.md`, the local snapshot README and overrides template only when those files do not already exist.

Safety behavior:
- Without `--apply`, it performs a check only and writes nothing.
- It never overwrites an existing root `AGENTS.md` or existing local overrides.
- It refuses to overwrite a locally modified managed snapshot file; reconcile the diff manually and rerun.
- It never deletes files, commits, pushes, merges or deploys.
- Removed upstream files are retained and reported for manual review.
- Use the script's output and the project's normal Git diff/PR process to review all changes.

To run the offline unit tests from a checkout of this repository:

```powershell
# From a checkout of the rules repository:
python -m unittest discover -s tests -p "test_sync_project_rules.py"

# From a project with the pinned snapshot:
python -m unittest discover -s docs/project-rules/UNIVERSAL/tests -p "test_sync_project_rules.py"
```

The script is a local helper, not a privileged GitHub Action. It uses read-only public repository access and requires the user or project agent to review and commit the resulting project changes.

## 13. Completion criteria

Adoption is complete only when the project has a working root instruction entry point, a local pinned snapshot, a lock manifest, a separate overrides record, documented conflicts/exceptions, and verified repository state. Merely adding a link to this repository is not full adoption.

## Related templates

- [Root AGENTS.md adoption template](../../templates/adoption/AGENTS.md)
- [Project rules lock manifest](../../templates/adoption/PROJECT-RULES-LOCK.template.json)
- [Project overrides template](../../templates/adoption/OVERRIDES.template.md)
