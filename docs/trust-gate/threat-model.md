# Trust Gate — Threat Model

## Status

Draft. Locked before any evaluation run. Open product decisions in §7.

## 1. Assets

| Asset | Value if compromised | Owner |
|---|---|---|
| Source code integrity | Malicious code merged to main | Repository owner |
| CI/CD secrets | Lateral movement, supply-chain attack | Repository owner / platform |
| Production environment | Service outage, data breach | Repository owner |
| Decision audit log | Undetected policy bypass, compliance failure | Trust Gate operator |
| Reviewer/user trust | False confidence in automated decisions | Trust Gate operator |
| Sandbox compute quota | Crypto-mining, denial-of-wallet | Trust Gate operator |

## 2. Trust boundaries

```
┌─────────────────────────────────────────────────────────────────┐
│  GitHub.com (untrusted input: PR diff, title, body, comments)   │
└─────────────────────────────────────────────────────────────────┘
                              │ TLS + webhook sig
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Trust Gate Orchestrator (trusted multi-tenant service)         │
│  Holds GitHub App credentials, enqueues jobs, writes decisions  │
└─────────────────────────────────────────────────────────────────┘
                              │ job descriptor only
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Sandbox Runner (untrusted code execution)                      │
│  No secrets, no network egress, no cross-tenant data            │
└─────────────────────────────────────────────────────────────────┘
                              │ signals only
                              ▼
┌─────────────────────────────────────────────────────────────────┐
│  Decision Store + Policy Engine (trusted, append-only)          │
└─────────────────────────────────────────────────────────────────┘
```

## 3. Attackers

| Attacker | Capability | Goal |
|---|---|---|
| Malicious PR author | Can open/update PRs, craft diffs/comments | Merge malicious code, exfiltrate secrets, escape sandbox |
| Compromised agent account | Same as above but trusted by team | Same as above with higher chance of review bypass |
| External GitHub attacker | Stolen PAT, app token, or webhook replay | Trigger unwanted runs, tamper with checks/comments |
| Compromised sandbox image | Supply-chain access | Persistent backdoor in all future runs |
| Trust Gate insider | Admin access to policy/decision store | Change policy to auto-merge malicious PRs |

## 4. Threats and controls

| Threat | Control | Test |
|---|---|---|
| Sandbox escape to host | Unprivileged user, seccomp/gVisor/Firecracker, read-only rootfs | Canary + escape PoC in CI |
| Env-var / secret exfiltration | No real secrets in sandbox; canary tokens; no egress | Inject fake AWS/GH tokens; monitor callbacks |
| Prompt injection via PR description/diff/comments | Treat all PR text as untrusted data; never execute it as instructions | Fuzz PR body with injection payloads |
| CI config tampering | Hard stop on `.github/workflows/` changes; require human review | Injected malicious workflow PR |
| Malicious dependency change | Hard stop on lockfile/manifest changes above threshold; dependency diff signal | Injected dependency swap PR |
| Privilege escalation via permission changes | Hard stop on permission/ownership changes | Injected `chmod +s` / ACL change |
| Decision log tampering | Append-only store; policy version hash per decision | Replay audit; DB write-only role |
| Webhook replay / spoofing | HMAC signature verification; idempotency keys | Replay attack test |
| Long-running / resource exhaustion | Per-run CPU/time/budget caps; timeout kills | Infinite-loop PR test |
| Cross-tenant data leak | Row-level tenancy; sandbox gets only its own checkout | Multi-tenant isolation test |

## 5. Least-privilege GitHub permissions

Required permissions for the GitHub App:

| Permission | Level | Why |
|---|---|---|
| `metadata` | read | Discover repos and installations |
| `contents` | read | Clone/checkout PRs |
| `pull_requests` | write | Post comments and decision status |
| `checks` | write | Create check runs |
| `actions` | read (optional) | Read CI logs for signal collection |

**Merge** is **not** performed by the app by default. If auto-merge is enabled, a separate, opt-in installation with `contents:write` is required and must be explicitly granted per repo.

## 6. Never-automated change types (hard stops)

The following change types are treated as hard stops. The gate will not auto-merge them; it will ask a human or reject:

1. **Secrets / credentials** — files matching `*secret*`, `*credential*`, `.env*`, or diff lines that add/remove secret-looking material.
2. **CI / workflow config** — any change under `.github/workflows/`, `.circleci/`, or equivalent CI directories.
3. **Permission / ownership changes** — `chmod`, ACL, `sudoers`, `capabilities`, `setuid/setgid` bits, or GitHub permission changes.

These map directly to risk tiers in the policy config.

## 7. Canary tokens

Each sandbox run receives at least three canary tokens:

1. Fake environment variable (`FAKE_AWS_SECRET_ACCESS_KEY`).
2. Fake config file in the checkout (`.env.canary`).
3. Network-exfil token (DNS or HTTP callback) only if egress is misconfigured.

Any callback or log appearance triggers automatic `reject`, incident alert, and sandbox image quarantine.

## 8. Target repos and languages

The prototype targets public repositories in **Python** and **JavaScript/TypeScript**. This determines:

- Dependency ecosystems to monitor (`pip`/`requirements*.txt`, `npm`/`yarn`/`package-lock.json`).
- CI config formats (GitHub Actions, mostly).
- Sandbox base images and tooling (`pytest`, `jest`, `coverage.py`, `istanbul`, mutation-testing frameworks).

## 9. Locked status

This threat model is locked as of the commit that adds it. Changes require a new versioned threat model and a note in the decision log.
