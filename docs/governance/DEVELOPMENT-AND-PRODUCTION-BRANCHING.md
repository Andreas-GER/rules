# Development and production branch strategy

**Status:** Repository operating standard  
**Applies to:** AI Studio, Gemini, Claude Code, ChatGPT/Codex, other coding agents and human contributors.  
**Related:** [GitHub default-branch delivery and merge policy](GITHUB-DEFAULT-BRANCH-DELIVERY-AND-MERGE-POLICY.md), [AI Studio ↔ GitHub workflow](../ai/GOOGLE-AI-STUDIO-GITHUB-WORKFLOW.md).

## 1. Goals and authority

GitHub is authoritative for repository history, review and integration. The repository's **currently configured default branch** is the canonical integrated development state. Read the branch name from GitHub; it is currently `main`, but may change.

The owner manually synchronizes the connected Google AI Studio workspace with that default branch in both directions. The owner initiates and controls every sync. The current AI Studio workspace is owner-confirmed to match the current GitHub default-branch state.

Agent/contributor changes are delivered through task branches and reviewed GitHub Pull Requests. The owner's manual AI Studio sync is a separate, explicitly owner-operated workflow; it does not authorize agents to push directly to the default branch or operate the live AI Studio app.

The repository maintains a separate `production` branch for deliberately promoted release history. Development work must never become the production baseline merely because it is integrated into the default branch.

## 2. Canonical branch roles

| Branch | Role | AI Studio sync | Allowed changes |
|---|---|---|---|
| Configured default (currently `main`) | Integrated development baseline | Owner-controlled manual bidirectional sync | Owner's manual sync; reviewed PR merges from agents/contributors |
| `production` | Production-ready release line | Never | Reviewed and intentionally promoted release candidates |
| `feature/*`, `fix/*`, `docs/*`, `test/*`, `architecture/*` | Isolated task branches | Not the normal AI Studio sync target | Scoped agent/contributor work, later integrated through PR |

The default branch name is dynamic. Do not hard-code `main` as the permanent sync target in code, scripts, docs or future automation. Resolve the live GitHub repository setting whenever the target is needed.

## 3. Owner's AI Studio workflow

- The connected AI Studio workspace is synchronized manually by the owner in either direction with the GitHub default branch.
- The owner decides when to pull GitHub changes into AI Studio and when to send AI Studio changes to GitHub.
- Before resolving a conflict or accepting an overwrite, preserve both sides and review their differences.
- After a sync, verify the intended state on both sides and record the resulting GitHub SHA when available.
- AI Studio must never be synchronized with `production`.
- Agents must not trigger sync, change the live AI Studio connection, overwrite/reset/re-import the workspace, or claim that a sync was performed.

## 4. Agent and contributor development workflow

1. Read the current GitHub default branch and its head SHA.
2. Create a short-lived task branch from the current default-branch head.
3. Inspect the working tree and relevant files before editing; preserve concurrent work.
4. Implement a bounded change and document its scope, decisions, risks and handoff.
5. Run relevant local tests, typecheck, lint, build and browser checks where available. Report skipped checks honestly. Do not start GitHub Actions/CI unless explicitly requested by the owner.
6. Push/create the task branch in GitHub and open a PR targeting the **currently configured default branch**.
7. Review changed files, diff, conflicts, checks and required approvals in GitHub.
8. Merge through GitHub only when the owner or an explicit standing delegation authorizes it and all applicable gates pass.
9. Verify the merged PR and resulting default-branch SHA on GitHub.
10. The owner may then manually synchronize the updated default branch into AI Studio.

Do not commit normal agent implementation work directly to the default branch. A direct commit exception requires explicit task-specific authorization. The owner's own manual AI Studio sync is a separate workflow and is not an agent write permission.

## 5. Production protection and promotion

The `production` branch is the canonical production source line.

- Never develop features directly on `production`.
- Never connect AI Studio bidirectional write sync to `production`.
- Promote only a deliberate release candidate from the current default branch after the release checklist and applicable tests pass.
- Promotion should use a reviewed GitHub PR from the configured default branch to `production`; identify release/version, source commit SHA, included changes, test evidence, migration/backup implications and rollback plan.
- For a hotfix, branch from `production`, implement and verify the fix, merge it into `production`, then back-merge the same fix into the current default branch so the lines do not diverge permanently.
- Tag the exact promoted production commit with an immutable version tag such as `v1.2.0`.
- Do not force-push, rewrite history or delete `production` as part of routine work.
- If GitHub permissions/settings do not enforce protection, report that enforcement is not configured.

## 6. GitHub repository settings

A repository administrator should configure:

### Configured default branch
- Keep the agreed default branch as the repository's integration target.
- Require PR review/checks only to the extent agreed by the owner and resource policy.
- Prefer traceable commits where practical.

### `production`
- Enable branch protection or a repository ruleset.
- Require PRs; disallow direct pushes and force pushes.
- Require human review for production promotion where practical.
- Require release evidence and applicable checks before merge.
- Restrict deletion and force-push.
- Avoid an expensive always-on CI matrix if it conflicts with the resource-aware CI policy; run the deliberate release gate instead.

These are recommended settings, not claims that GitHub has already enforced them. Verify actual rulesets/branch protection before relying on enforcement.

## 7. Release flow

```text
Owner's AI Studio workspace
       |  manual bidirectional sync
       v
configured GitHub default branch <--- reviewed PRs --- agent task branches
       |
       | release candidate + checks
       v
reviewed promotion PR
       |
       v
   production
       |
       v
immutable version tag
       |
       v
deployment / release
```

## 8. Current repository facts

Verified from GitHub on 10 December 2026:
- Repository: `Andreas-GER/ProjectOps-AI-Studio`.
- GitHub currently reports `main` as the configured default branch.
- The main head at the latest policy review was `f36e3e2c9553892110885237a8e7c71cf0009426`.
- The owner confirms that the connected AI Studio workspace currently matches this GitHub state and is manually synchronized in both directions with the configured default branch. This is owner confirmation, not an independent live UI inspection by an agent.
- The `production` branch was previously created from a main baseline; its current head and protection state must be refreshed before a release.
- The branch API previously reported branches as unprotected. Do not describe branch protection/ruleset enforcement as active without a current check.
- CI workflows are governed by `docs/testing/CI-RESOURCE-POLICY.md`; do not start or modify GitHub Actions/CI unless explicitly requested.

## 9. Agent completion checklist

Before handoff, report:

1. Repository and currently configured default branch.
2. Task branch and PR URL.
3. Commit SHA(s) created and resulting merge SHA if merged.
4. Files and behavior changed.
5. Local checks run and exact outcomes; checks not run.
6. Hosted workflows run, skipped or pending.
7. Whether `production` was touched (normally no).
8. Migration, backup, security, rollback and open-conflict risks.
9. Whether the owner needs to manually sync GitHub ↔ AI Studio.
10. Next recommended action.

**Non-negotiable:** GitHub is the integration/merge authority; the currently configured default branch is the integrated development baseline; the owner manually controls bidirectional AI Studio synchronization; `production` is promoted release history. Do not conflate them.
