# Security principles

Use this file when the design has trust boundaries, handles identity, processes secrets, or stores sensitive data.

## Trust boundaries

- Draw a boundary around every component that runs with different privileges.
- Authenticate and authorize at every boundary, not just the edge.
- Assume the network inside the boundary can be compromised.

## Identity and access

- Use a managed identity provider for authentication.
- Authorize with the smallest scope that allows the work: roles, attributes, or policies.
- Treat service accounts like user accounts: rotate credentials, audit access, and revoke promptly.
- Do not pass user identity through unverified headers.

## Data protection

- Encrypt data in transit with TLS. Encrypt data at rest with platform-managed or customer-managed keys.
- Hash passwords with a slow algorithm and salt.
- Tokenize or encrypt sensitive fields before storing.
- Log access to sensitive data. Do not log secrets or full tokens.

## Secrets

- Store secrets in a dedicated secrets manager, not in code, config files, or environment variables in images.
- Inject secrets at runtime, not build time.
- Rotate secrets regularly and after suspected compromise.

## Agentic workloads

- Sandboxes running model-generated code are untrusted. Isolate them from the harness, other tenants, and production data.
- Each tool call should see only the disks, directories, and network endpoints it needs.
- Audit every tool call: who, what, when, and what changed.

## Failure modes

- Tenant escape: one tenant reads or writes another tenant's data.
- Privilege escalation: a low-privilege component gains high-privilege access.
- Secret leak: a credential appears in logs, images, or public repositories.
- Supply chain: a dependency or base image is compromised.
