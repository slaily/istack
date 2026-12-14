# Attack surface

Load for every run, before tracing sinks.

## Assets and attackers

- Name the assets first: data, credentials, money, compute, and reputation. Rank them by damage if lost.
- Name the attackers: anonymous internet user, authenticated user, other tenant, malicious insider, compromised dependency, and content an LLM reads.
- Avoid: starting from a vulnerability catalog → start from the assets and the attackers.

## Entry points and boundaries

- List every entry point: HTTP routes, queue consumers, webhooks, cron jobs, CLI args, file uploads, admin tools, CI triggers, and LLM tool calls.
- Mark a trust boundary wherever privilege, tenant, or network zone changes. Note which side authenticates and which side authorizes.
- For each LLM or agent component, mark the three legs: access to private data, exposure to untrusted content, and a channel that can send data out. A component with all three legs is `critical` until code removes one.
- Avoid: one boundary at the edge → a boundary at every privilege change, including service to service.

## Flows most often missed

- Check password reset, invite and sharing links, file export, third-party webhooks, background jobs that act as a user, and admin impersonation.
- Avoid: auditing only the main user flow → include these flows in scope or list them under "Not checked".

## Mitigations

- Give each finding a fix that names the control, where it runs, and what it rejects.
- Avoid: "add validation" or "use encryption" → the specific control and its location.
