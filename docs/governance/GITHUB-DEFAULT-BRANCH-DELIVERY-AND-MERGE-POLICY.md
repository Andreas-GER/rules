# GitHub default-branch delivery and merge policy

**Policy ID:** GOV-GH-001  
**Version:** 0.1.0  
**Status:** Reusable working baseline  
**Applies to:** Repositories where GitHub is the approved source-control and collaboration platform.

## 1. Purpose

GitHub is the authoritative environment for repository collaboration, review and integration. The repository's configured default branch is the canonical integrated state. Local workspaces may be used for editing and testing, but must not become an alternative merge authority.

## 2. Default rule

1. Identify the repository's configured default branch from GitHub; never assume it is named `main` or `master`.
2. Make changes on a clearly named working branch, except where an explicitly approved repository policy permits direct default-branch edits for small documentation-only changes.
3. For changes requiring integration, push/create the branch in GitHub and open a Pull Request targeting the configured default branch.
4. Review the diff, changed files, conflicts, checks, approvals and repository protection requirements in GitHub.
5. Perform the merge through GitHub's PR merge operation/UI/API into the configured default branch. Do not perform a local merge and then treat it as the authoritative integration.
6. Verify the merged PR state and resulting default-branch commit on GitHub.

## 3. Approval and authority

Creating a branch or PR does not itself authorize merging. Merge only when the project owner or approved repository policy authorizes it and all required checks/reviews pass. Never bypass branch protection, required reviews, status checks or repository rules.

If the user explicitly delegates merge authority for a defined class of low-risk changes, record that delegation and its limits. Otherwise request approval before merging.

## 4. Required PR content

A PR SHOULD include:
- Purpose and scope.
- Summary of changes.
- Linked issue/task where available.
- Acceptance criteria and verification evidence.
- Tests/checks run and skipped.
- Risks, compatibility and migration notes.
- Documentation/changelog impact.
- Rollback or recovery notes where relevant.

## 5. Conflict and failure handling

- Refresh the target branch and inspect conflicts in GitHub.
- Do not force-push or rewrite shared history unless explicitly authorized.
- If checks fail, report the exact failure and do not claim readiness.
- If the PR becomes stale, update it through a reviewed GitHub workflow.
- If GitHub integration is unavailable, stop before claiming merge; preserve the branch and provide the exact blocker.

## 6. Direct commits to default branch

Direct commits are an exception, not the general workflow. They MAY be used only when:
- The repository permits them.
- The change is low-risk, small and readily reversible.
- No review or PR is required by project policy.
- The user or repository policy has authorized this mode.

Security-sensitive changes, application behavior changes, schema/data migrations, release changes and broad governance changes SHOULD use a PR.

## 7. Verification record

After integration, record:
- PR URL and number.
- Target default branch.
- Merge method and resulting merge commit SHA.
- Final merged status and timestamp where available.
- Checks/reviews and any exceptions.
- Follow-up tasks.

Never state "merged" based only on a successful branch commit or an open PR.
