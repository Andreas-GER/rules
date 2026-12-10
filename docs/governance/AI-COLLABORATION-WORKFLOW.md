# AI and developer collaboration workflow

**Status:** Repository operating standard  
**Applies to:** ChatGPT, Google AI Studio/Gemini, Claude/Claude Code, Codex, other agents, and human developers

## 1. GitHub is the durable coordination record

Chats and local agent sessions are temporary. Decisions and work that should survive a session must be recorded in this repository.

Use:
- Issues for tasks, questions, decisions and research assignments
- Issue comments for progress notes, blockers and handoffs
- Branches for isolated changes
- Pull requests for reviewable changes and collaboration
- Commits for exact change history
- ADRs for material architecture decisions
- Project status and changelog for durable milestones

Do not rely on one AI provider's chat history as the only source of project context.

## 2. Standard onboarding for every agent

1. Read README.md and AGENTS.md.
2. Read docs/governance/PROJECT-STATUS.md.
3. Read the relevant PRD, MVP and architecture documents.
4. Inspect the current issues, pull requests, branches and latest commits.
5. Check whether another contributor already owns the same task/files.
6. State the task, scope, non-goals and planned verification before implementation.

## 3. Task assignment

Every substantial task should have:
- One canonical GitHub issue
- One accountable human owner or explicitly named agent
- A bounded scope
- Acceptance criteria
- Expected files/components
- Dependencies and risks
- A test and documentation plan

The person or orchestrator assigning work should avoid assigning overlapping tasks to agents that edit the same files or modules.

If work is split between agents, create separate issues or clearly bounded sub-tasks and define the integration owner.

## 4. Branch and pull request convention

The canonical policy is [Development and production branch strategy](DEVELOPMENT-AND-PRODUCTION-BRANCHING.md).

- `main` is the default development/integration branch and the only branch connected to AI Studio bidirectional GitHub synchronization.
- Agents are authorized to implement scoped code and documentation changes on `main` when using AI Studio or when the active workflow requires the synchronized default branch.
- Use short-lived `feature/*`, `fix/*`, `docs/*`, `research/*` or `test/*` branches when the tool workflow supports them without disrupting AI Studio synchronization.
- `production` is a separate release line. Never develop directly on it, connect AI Studio to it, or promote changes implicitly.
- Promote a reviewed and verified release candidate from `main` to `production` deliberately, preferably through a pull request.
- Do not let multiple agents modify the same branch/files concurrently without explicit coordination.
- Do not force-push over another contributor's work. Resolve conflicts by reviewing both sides.
- Direct implementation rights on `main` do not authorize deployment, destructive operations, secret changes or production promotion.

## 5. Agent identity and execution report

At task start, record:
- Tool/provider and agent identity
- Model/version where available
- Human assigning the task
- Issue number
- Branch
- Files or areas owned
- Start date

At completion, record:
- Commit, branch and PR
- Summary of changes
- Tests run and actual results
- Failed/skipped tests
- Risks and known limitations
- Decisions made or requested
- Follow-up issue links

Do not include secrets, raw credentials, private customer data or unnecessary personal data in comments.

## 6. Cross-agent handoff

A handoff comment should use this structure:

### Handoff
- **From:** agent/tool and version
- **To:** next owner/agent or unassigned
- **Issue:** #N
- **Branch/PR:** exact link
- **Completed:** concise verified list
- **Remaining:** exact unfinished work
- **Decisions:** accepted/proposed/open, with ADR links
- **Validation:** commands and results
- **Warnings:** conflicts, risks, failing tests or missing access
- **Next action:** one concrete step

The receiving agent must inspect the repository state and not assume that uncommitted local work is available.

## 7. AI Studio and GitHub synchronization

AI Studio's bidirectional GitHub synchronization uses the repository's configured default branch. Therefore, while AI Studio is connected, `main` MUST remain the default development/integration branch.

- Connect AI Studio to this repository's default branch (`main`), not `production`.
- Treat AI Studio as a synchronized editor of the development line, not as a production deployment mechanism.
- Confirm repository, branch and latest commit before editing.
- Synchronize/pull before switching between AI Studio and another agent; inspect diffs and resolve conflicts deliberately.
- Avoid simultaneous edits to the same files from multiple tools or agents.
- Verify that changes reached the intended GitHub commit after synchronization.
- Keep generated secrets, environment files and local data out of commits.
- Production promotion is a separate, explicit release operation.

Do not assume synchronization is instantaneous or conflict-free. Verify actual state in GitHub.

## 8. Communication and decision authority

AI agents may research, propose and implement within assigned scope. They do not silently approve:
- Security architecture
- Data retention or privacy policy
- License and legal conclusions
- Production deployment
- Destructive migrations
- Secret or permission changes
- Product scope changes with material cost implications

Record a proposal and request the responsible human decision. Once approved, document it as an ADR or decision register entry.

## 9. Status updates

Update docs/governance/PROJECT-STATUS.md when:
- A major phase changes
- A significant architecture decision is accepted
- A milestone is completed
- The recommended next action changes
- The implementation status materially changes

Update CHANGELOG.md for meaningful project-level milestones. Do not add trivial comments for every small edit.

## 10. Repository protections to configure

Before accepting multiple external contributors:
- Require pull requests for main
- Require at least one review for sensitive implementation changes
- Require CI checks before merge
- Protect release tags
- Enable secret scanning and dependency alerts where available
- Define who can merge and administer
- Restrict GitHub Actions permissions to least privilege
- Add CODEOWNERS for security, tenancy and publication code as implementation appears

These protections are recommendations; do not claim they are enabled until the repository settings are actually inspected and verified.