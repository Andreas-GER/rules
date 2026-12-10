# Google AI Studio ↔ GitHub workflow for ProjectOps

**Status:** Operating standard; owner-confirmed manual bidirectional synchronization  
**Last reviewed:** 10 December 2026  
**Repository:** https://github.com/Andreas-GER/ProjectOps-AI-Studio  
**GitHub integration branch:** The repository's currently configured default branch (currently `main`; never hard-code this name in procedures or tooling)  
**Related policy:** [Development and production branch strategy](../governance/DEVELOPMENT-AND-PRODUCTION-BRANCHING.md)  
**Conflict-resolution issue:** https://github.com/Andreas-GER/ProjectOps-AI-Studio/issues/131  
**Official reference:** https://ai.google.dev/gemini-api/docs/aistudio-build-mode

## 1. Confirmed operating model

The owner has confirmed the following facts:

- The current Google AI Studio ProjectOps workspace contains the same current development state as the GitHub repository's current default branch.
- AI Studio and GitHub are connected for **manual, bidirectional synchronization**.
- The owner personally initiates and controls synchronization in either direction.
- The GitHub branch used for this connection is always the repository's **currently configured default branch**. If GitHub's default branch is renamed or changed, the new default branch becomes the sync target; do not assume that it is permanently named `main`.
- The current repository is `Andreas-GER/ProjectOps-AI-Studio`. Do not use the historical repository `Andreas-GER/projectops` for new work.

GitHub remains authoritative for repository history, review, branch integration and the integrated code state. AI Studio is the active application editing workspace. The owner-controlled sync is the bridge between them; it is not an autonomous background sync and agents must not initiate it.

**Current baseline:** On 10 December 2026, GitHub reported `main` as the default branch and its head was `f36e3e2c9553892110885237a8e7c71cf0009426`. The owner confirms that AI Studio currently matches this GitHub state. This is owner confirmation, not a claim that an agent independently inspected the live AI Studio UI.

## 2. Responsibilities and write boundaries

### Owner-controlled AI Studio sync

- Only the owner initiates the manual AI Studio ↔ GitHub sync.
- The sync direction may be AI Studio → GitHub or GitHub → AI Studio, according to the owner's intent.
- The target is always the GitHub repository's current default branch.
- Before accepting a sync that reports conflicts or divergent changes, preserve both sides and review the differences. Never blindly overwrite one side.
- After syncing, the owner can confirm that both sides show the intended current state.

### AI coding agents and GitHub contributors

- Agents may inspect the current default branch, create task branches, commit scoped changes to those branches and open Pull Requests.
- Agents must not operate the live AI Studio workspace, trigger its sync, overwrite/reset/re-import it, or claim to have done so.
- Agents must not make direct commits to the GitHub default branch. Their changes reach it through the reviewed GitHub PR process.
- The owner's manual AI Studio sync is an explicit owner-operated workflow and is separate from agent delivery via PR.
- Never target the `production` branch for AI Studio synchronization.

## 3. Default-branch resolution

At the start of every task or handoff, read the repository metadata from GitHub and use its current `default_branch` value.

- Today the value is `main`; that is a current fact, not a permanent policy constant.
- Do not hard-code `main` into scripts, instructions, integration logic or future automation as the universal target.
- If the default branch changes, update documentation examples and branch policies where useful, but the operational rule follows GitHub's live repository setting.
- The AI Studio connection is expected to follow that current default branch. If the owner observes that the connected app targets another branch, stop and resolve the configuration before syncing.

## 4. Manual sync procedure

For each manual synchronization, the owner should:

1. Confirm the repository is exactly `Andreas-GER/ProjectOps-AI-Studio`.
2. Confirm the current GitHub default branch in repository settings/API; do not rely on a remembered branch name.
3. Check the latest GitHub commit and the AI Studio workspace's current state.
4. Identify the intended sync direction: AI Studio → GitHub, GitHub → AI Studio, or a conflict-aware reconciliation before either direction.
5. If either side has changed since the last common state, preserve both sides and compare the changes before accepting an overwrite or conflict resolution.
6. Review added, modified, deleted and renamed files. Pay particular attention to overlapping edits, generated files, secrets, configuration, architecture decisions, tests and changelog entries.
7. Resolve conflicts deliberately, retaining all unrelated changes. Do not select an all-files “take one side” action unless the owner has explicitly reviewed and chosen that outcome.
8. Complete the manual sync using the AI Studio/GitHub controls.
9. Verify the resulting GitHub commit/branch state and that AI Studio displays the intended resulting project state.
10. Record the resulting GitHub SHA, sync direction, conflict decisions and any checks performed in the relevant issue/PR or handoff.

If the UI cannot clearly show the changes or the effect of a sync, stop before a destructive action. Preserve/export the AI Studio state and use a controlled GitHub branch/PR recovery process instead.

## 5. Conflict handling

A conflict may occur when AI Studio and GitHub have both changed since the last common synchronized state. This is different from a GitHub PR merge conflict between two task branches.

Use a three-way comparison when a trustworthy common base is available:

- **Base:** last mutually synchronized GitHub commit/state.
- **AI Studio side:** changes made in the workspace since that base.
- **GitHub side:** changes committed to the default branch since that base.

Classify files as added, modified, deleted or renamed on each side.

- One-sided changes: preserve them.
- Same file changed on both sides: inspect line-level and semantic differences and merge intentionally.
- Delete versus modify: treat as a conflict; do not silently delete or resurrect.
- Rename versus edit: confirm file identity and preserve both the rename and relevant edits.
- Unrelated changes: keep both; avoid broad snapshot replacement.

If the sync interface does not expose a reliable base or complete diff, do not pretend a formal three-way merge is available. Preserve/export both states and reconcile through a reviewed feature branch and GitHub PR, then let the owner perform the manual sync.

## 6. Concurrency and handoff

- The owner controls the live AI Studio workspace and its sync actions.
- Agents work in isolated GitHub task branches and must not edit the live AI Studio workspace concurrently.
- Before a task branch is merged, review whether AI Studio has independently changed the same files. The owner decides when to sync the merged GitHub default-branch state back into AI Studio.
- Record branch, SHA, changed files, sync direction and unresolved conflicts in handoffs.
- Keep AI Studio/GitHub synchronization conflicts distinct from GitHub PR-to-PR merge conflicts.

## 7. Handoff record template

```text
Repository: Andreas-GER/ProjectOps-AI-Studio
GitHub default branch (read live):
GitHub head SHA before sync:
AI Studio state/reference:
Sync direction: AI Studio -> GitHub / GitHub -> AI Studio / reconciliation
Last common synchronized SHA (if known):
AI Studio changes (added/modified/deleted/renamed):
GitHub changes (added/modified/deleted/renamed):
Conflicts and resolution decisions:
Files intentionally preserved:
Resulting GitHub commit SHA:
GitHub state verified: yes/no
AI Studio state verified by owner: yes/no
Build/tests actually run:
Backend/database/auth/secrets/deployment changed: yes/no (details)
Remaining risks/open conflicts:
Next owner and next action:
```

## 8. Security, privacy and preview boundaries

- Never place API keys, OAuth tokens, passwords, production data or customer records in prompts, fixtures, source files or commit messages.
- Do not activate Firebase, user sign-in, persistent storage, Google Workspace access, public deployment or cloud resources unless separately approved for the relevant task.
- Keep Vite's `allowedHosts` as an explicit hostname array; never set it to `true`. For a required preview hostname, use `PROJECTOPS_ALLOWED_HOSTS` or `__VITE_ADDITIONAL_SERVER_ALLOWED_HOSTS` with hostnames you control only (no protocol, port, path, wildcard or generic TLD).
- The AI Studio preview's `0.0.0.0:3000` listener is acceptable only for an isolated development preview, not as authentication or network isolation.
- AI Studio app sharing may disclose source code to recipients. Check access and content before sharing.
- If an unapproved server/Firebase/API integration, secret or deployment is introduced, stop and record it; do not treat it as an approved part of the prototype.

Never claim a sync, build, test, deployment or app-state verification unless the corresponding result was actually observed. Owner-confirmed sync status must be identified as owner-confirmed.
