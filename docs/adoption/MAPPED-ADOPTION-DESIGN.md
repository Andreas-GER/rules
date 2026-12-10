# Explicit mapped adoption – implementation design

**Status:** Integrated implementation; automated verification passed for the latest code changes; a subsequent documentation-only clarification records the filesystem threat model; independent maintainer review pending  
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
- When converting a legacy snapshot lock to mapped mode, the previous snapshot inventory is retained under `snapshot.legacy_snapshot` with its original source commit, path, file hashes and preservation timestamp. This is provenance only: mapped mode does not update or delete those legacy snapshot files.
- Check-only remains the default; writes require an explicit apply flag.
- The lock records the canonical repository, observed default branch, immutable commit SHA, source-to-local mapping and SHA-256 per managed file.
- No commits, pushes, merges, branch promotions or deployments are performed.

## Current implementation boundary

The current feature branch connects the mapping validator to the existing synchronizer CLI through `--mapping-file`, adds mapped-mode lock metadata, preserves legacy snapshot locks (an absent `snapshot.layout` is interpreted as `snapshot`), and adds workflow-level and schema-compatibility tests. The default snapshot flow remains unchanged. GitHub Actions run [#41](https://github.com/Andreas-GER/rules/actions/runs/48610680781) passed the complete test suite and JSON Schema compatibility tests on Python 3.10, 3.11 and 3.12 for PR head `9fbf0af222192e340eb49cfc2ef5de435ccee388`. Regression tests include stale-lock retention, Windows path ambiguities, case-insensitive previous-lock destinations and active/stale destination collisions. The PR remains Draft pending independent maintainer review.

## Filesystem threat model

Destination validation rejects existing symlink components and confirms that resolved paths remain inside the project root. Writes use temporary files and atomic replacement. These checks reduce accidental traversal and symlink-following risks, but they are not a complete defense against a hostile process that can concurrently mutate the adopter's filesystem between validation and write (a time-of-check/time-of-use race). The current CLI assumes the project workspace is not being actively manipulated by an untrusted local actor during synchronization. Environments requiring protection against that stronger threat model should use directory-descriptor-relative operations and no-follow flags, or run synchronization in an isolated workspace; this hardening is not claimed by the current implementation.

## Required follow-up

1. Independent maintainer review of the complete PR diff, especially filesystem path handling and mapped-lock migration behavior.
2. Confirm the implementation against a real adopter repository using check-only mode first.
3. Keep this PR in Draft and Issue #4 open until review findings are resolved and the maintainer explicitly approves the change.
