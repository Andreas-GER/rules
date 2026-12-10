# Explicit mapped adoption – implementation design

**Status:** Draft integrated implementation; verification pending  
**Issue:** [#4](https://github.com/Andreas-GER/rules/issues/4)  
**Compatibility:** Existing pinned-snapshot mode remains the default and is not changed by this foundation.

## Purpose

Some repositories already store canonical rule documents at their established paths. Copying these documents into a second snapshot tree creates duplicate sources. Mapped adoption will allow a maintainer to explicitly map selected canonical source paths to existing local paths.

## Mapping file

The opt-in mapping file is UTF-8 JSON, version 1, with a `mappings` object. Each key is a canonical source path and each value is a path relative to the adopter repository root. Destinations must be unique. Absolute paths, drive prefixes, backslashes, traversal, symlinks, protected instruction/lock files, and the snapshot destination are rejected.

## Adoption and update safety

- A missing destination may be adopted.
- An existing destination with byte-identical UTF-8 content may be registered as managed.
- An existing divergent destination without a prior lock entry is a conflict. It is never overwritten.
- A later update is allowed only if local content still hashes to the previous lock entry.
- A post-adoption local edit is a conflict and must be reconciled manually.
- Removed upstream sources are retained and reported; no automatic deletion.
- Check-only remains the default; writes require an explicit apply flag.
- The lock records the canonical repository, observed default branch, immutable commit SHA, source-to-local mapping and SHA-256 per managed file.
- No commits, pushes, merges, branch promotions or deployments are performed.

## Current implementation boundary

The current feature branch connects the mapping validator to the existing synchronizer CLI through `--mapping-file`, adds mapped-mode lock metadata, preserves legacy snapshot locks (an absent `snapshot.layout` is interpreted as `snapshot`), and adds workflow-level tests. The default snapshot flow remains unchanged. This is still a draft until the complete offline test suite and schema validation have actually been executed.

## Required follow-up

1. Execute `python -m unittest discover -s tests -v` on Python 3.10+ and fix any failures.
2. Validate the lock schema against both a legacy snapshot fixture and a mapped lock fixture.
3. Add/verify regression coverage for repeated mapped updates, local edits, mapping changes, stale entries and symlink destinations.
4. Review the complete PR diff for compatibility and path-safety issues before requesting maintainer review.
5. Keep this PR in draft and Issue #4 open until test and schema-validation evidence is recorded.
