# Project rules update checklist

Use this checklist for every update of a project's pinned universal rules snapshot.

## Before update
- [ ] Read the project's root `AGENTS.md`, lock manifest and overrides.
- [ ] Check the working tree and preserve unrelated/uncommitted work.
- [ ] Read the current default branch from GitHub repository metadata.
- [ ] Resolve the new source to an immutable commit SHA.
- [ ] Compare the current pinned SHA with the proposed SHA.

## Review
- [ ] Produce a file-level diff.
- [ ] Identify additions, modifications, deletions and renames.
- [ ] Detect local modifications inside the managed snapshot.
- [ ] Review changes to instruction hierarchy, approval boundaries, security, privacy and quality.
- [ ] Check links and relative paths after copying files into the project.
- [ ] Validate changed JSON files against their schemas.
- [ ] Record any project-specific conflict and its authorized resolution.

## Delivery
- [ ] Update snapshot and lock manifest together.
- [ ] Do not overwrite root `AGENTS.md` or project overrides.
- [ ] Update local references if files moved or were renamed.
- [ ] Run applicable project checks.
- [ ] Create a feature branch and pull request.
- [ ] State exact source commit, changed files, checks and unresolved issues in the PR.
- [ ] Merge only through the project's approved GitHub process.
- [ ] Verify the resulting default-branch commit and PR state.

## Status vocabulary

Use `PASS`, `FAIL`, `NOT RUN`, `BLOCKED` or `N/A (reason)`. Never report an unrun check as passing.
