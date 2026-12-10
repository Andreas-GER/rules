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

1. Integrate the mapping file as an explicit CLI option without changing the default snapshot mode.
2. Extend lock parsing/writing with an unambiguous layout discriminator and backwards compatibility for existing v1 snapshot locks.
3. Validate source coverage and all destinations before any write.
4. Ensure check-only mode performs no writes and report adopt/update/conflict/stale states.
5. Add end-to-end fixture tests for both layouts.
6. Run the full offline test suite and schema validation before marking this feature ready.
