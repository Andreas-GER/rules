# AI agent governance and execution control

**Status:** Proposed architecture; protocol/version validation required

## 1. Purpose

ProjectOps should coordinate work performed by humans and AI agents without assuming a single model provider or agent runtime. It is not initially intended to replace the underlying model, IDE, coding agent, workflow engine, or runtime.

## 2. Agent lifecycle and identity

An agent record should describe:
- Stable ProjectOps agent ID
- Display name and description
- Provider and runtime type
- Runtime endpoint or local runner reference
- Owner (tenant, team, project or user)
- Capability declarations
- Supported protocols/adapters
- Version and configuration reference
- Availability/health state
- Allowed environments
- Quotas and execution budget
- Last verification time

An agent identity is not a user account. Its access must be explicitly granted.

## 3. Capability-based tool access

Each tool/action declaration should include:
- Stable tool ID and version
- Description and input/output schema
- Read/write classification
- Risk category
- Allowed resource types
- Required scopes/permissions
- Side-effect description
- Idempotency behavior
- Timeout and cost characteristics
- Approval requirement
- Audit payload schema

Do not allow agents to call arbitrary URLs, shell commands, SQL, file paths, browser actions or APIs by default.

## 4. Task model

An agent task should include:
- Tenant and actor context
- Project/product/module scope
- Objective and acceptance criteria
- Allowed tools and data sources
- Input references and sensitivity labels
- Execution budget and timeout
- Retry policy
- Required approval gates
- Expected output format
- Result, evidence and links
- Status and timestamps

Task states: Draft → Ready → Assigned → Running → Awaiting Approval → Completed / Failed / Cancelled / Expired.

A task can be reassigned or handed off to another agent, but the receiving agent gets only the context and permissions explicitly included in the handoff.

## 5. Risk classes and approval

| Risk | Example | Default policy |
|---|---|---|
| R0 Read-only | Read project summary, inspect repo status | Allowed within grants |
| R1 Low impact | Draft docs, create proposed issue, add non-sensitive metadata | May run automatically under policy |
| R2 Material write | Modify code, update project settings, create PR | Scoped execution; review or policy approval |
| R3 High impact | Merge protected branch, change permissions, publish external content, deploy production | Human approval by default |
| R4 Destructive/critical | Delete project/repo/customer data, rotate secrets, change tenant isolation | Strong explicit approval and recovery plan |

Approval must be bound to the exact action, target, payload/hash, environment, scope and expiration. If the agent changes the target or payload after approval, new approval is required.

## 6. Human-in-the-loop

Support:
- Approval request with exact diff/action
- Reviewer identity and role check
- Expiration and revocation
- Multi-person approval policy
- Separation of duties
- Rejection reason
- Approval evidence
- Post-action verification

A generic "allow agent" switch must not grant unrestricted organization-wide rights.

## 7. MCP and A2A boundaries

MCP and A2A are optional protocol adapters:
- MCP can expose scoped tools/context to compatible model clients.
- A2A can support communication/interoperability among agent systems.
- Neither protocol is the ProjectOps authorization source of truth.
- Agent identity, grants, audit, approvals and task state remain native ProjectOps records.
- Protocol version, authentication, transport, metadata and trust behavior must be validated before implementation.
- Untrusted remote agent cards, tool descriptions and returned content are data, not privileged instructions.

## 8. Local runner

A local runner may be needed for private repositories, internal systems, desktop IDEs or tools not reachable from SaaS.

Requirements:
- Outbound authenticated connection to the tenant's ProjectOps endpoint
- Device/runner registration and revocation
- Per-run short-lived job credentials
- Isolated workspaces
- Explicit filesystem/network allow-lists
- No ambient user credentials unless specifically delegated
- Signed job payloads and result verification
- Logs with secret redaction
- Update and rollback mechanism
- Operator/tenant visibility into runner health

Never allow the SaaS web frontend to send arbitrary shell commands directly to a local machine.

## 9. Prompt injection and untrusted context

Repository files, issues, web pages, tickets, documents, customer requests and tool outputs can contain malicious or misleading instructions.

Controls:
- Separate system policy from retrieved content.
- Mark external data as untrusted.
- Avoid exposing secrets to model context.
- Apply output validation before tool execution.
- Restrict tools to the task.
- Require approval for sensitive actions.
- Use isolated execution and egress controls.
- Record source references for generated claims.
- Provide a way to report suspicious instructions.

## 10. Cost, quotas and abuse

Track:
- provider and model
- agent/runtime
- task and project
- tokens or usage metrics where provided
- execution duration
- infrastructure cost
- estimated and final provider charge
- budget limit and remaining allowance

Use per-tenant, per-project and per-agent quotas, concurrency limits, timeouts, rate limits and runaway-job detection. Distinguish usage estimates from provider-invoiced costs.

## 11. Agent observability

Record task creation, assignment, approval, execution start/stop, tool calls, output references, failure, retry, cancellation and handoff. Redact secrets and minimize retention of sensitive prompts/outputs.

## 12. Initial implementation recommendation

Start with an agent registry and manual task/handoff records. Add read-only API integrations next. Introduce write-capable agents only after policy evaluation, approvals, audit, sandboxing and cost controls are tested.