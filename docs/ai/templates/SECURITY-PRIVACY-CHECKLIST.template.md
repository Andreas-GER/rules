# Security and privacy checklist – [PROJECT]

Use this checklist proportionately. Mark each item **YES**, **NO**, **N/A (reason)** or **NOT VERIFIED**. A NO/NOT VERIFIED on a material risk blocks release until resolved or explicitly accepted by the authorized owner.

## Data and privacy
- [ ] Data inventory, purpose and lawful/contractual basis documented where applicable.
- [ ] Personal/sensitive data minimized; retention and deletion rules defined.
- [ ] Data residency, processors, cross-border transfers and user notices reviewed where applicable.
- [ ] Export, correction and deletion workflows considered.
- [ ] Production data excluded from development fixtures, prompts and test logs.

## Identity and access
- [ ] Authentication and session lifecycle are appropriate to the risk.
- [ ] Authorization is enforced server-side at every relevant boundary.
- [ ] Least privilege, role separation and privileged access are defined.
- [ ] Tenant/customer isolation and direct-object-reference attacks are tested where relevant.
- [ ] Account recovery, token expiry, revocation and MFA requirements considered.

## Application and integration security
- [ ] Inputs are validated; outputs encoded; unsafe content is treated as untrusted.
- [ ] Secrets are stored outside source control and rotated/revoked safely.
- [ ] Dependencies, build artifacts and supply-chain risks are reviewed.
- [ ] APIs use scoped credentials, rate limits and safe error handling.
- [ ] Webhooks, uploads, imports and external content are authenticated/validated as appropriate.
- [ ] Logs avoid secrets and unnecessary personal data.

## Infrastructure and operations
- [ ] Environments are separated; production access is restricted and auditable.
- [ ] TLS and secure configuration are used where applicable.
- [ ] Backups are protected and restore has been tested.
- [ ] Monitoring, incident response and vulnerability reporting are defined.
- [ ] Deployment and rollback procedures are documented.

## AI-specific controls (if applicable)
- [ ] Prompt injection and untrusted retrieval/tool output are considered.
- [ ] Tool permissions and approval gates follow least privilege.
- [ ] Sensitive data is not sent to model/provider without an approved basis.
- [ ] Human review is required for consequential or irreversible actions.
- [ ] Model output is validated before execution or persistence.

## Release decision
- Critical findings:
- Accepted residual risks (owner + expiry/review date):
- Evidence/links:
- Reviewer and date:
- Decision: [GO / NO-GO / CONDITIONAL]
