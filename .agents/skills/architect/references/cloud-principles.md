# Cloud principles

Use this file when the design involves cloud resource choice, multi-tenancy, cost modeling, observability, or vendor portability.

## Core principles

- **Right-size by actual use, not peak.** Provision for the workload that runs, not the worst-case machine you might need.
- **Make multi-tenancy safe.** One tenant's workload must not read another tenant's data, exhaust shared quotas, or crash shared services.
- **Design for observability from the start.** Emit metrics, logs, and traces. Each component should be debuggable independently.
- **Run compute near the user or the data.** Edge regions reduce latency and improve resilience when centralized regions fail.
- **Keep state close to compute.** Stateful workloads need volumes or databases in the same region as the machines that use them.

## Cost

- **Idle resources dominate agent bills.** Prefer billing by bytes stored or per-call over provisioned capacity or always-on machines.
- **Measure total cost of ownership.** Include data transfer, egress, snapshot storage, and operational time.
- **Set hard limits.** Per-tenant quotas, per-call timeouts, and spend caps prevent runaway costs.

## Reliability

- **Replicate across availability zones.** A single zone is a single failure domain.
- **Use managed services for undifferentiated heavy lifting.** Databases, queues, and object stores are usually cheaper to operate than self-hosted equivalents at scale.
- **Automate recovery.** Health checks, auto-restart, and circuit breakers reduce pager load.
- **Deploy region-aware.** Route users to the nearest healthy region. Let regions degrade independently rather than fail globally.

## Portability

- **Store data in open formats.** Prefer Parquet, JSON, plain text, or ordinary S3 objects over proprietary formats.
- **Own the data plane.** If leaving the vendor requires a migration, the design is not portable.
- **Avoid vendor-specific control-plane APIs in hot paths.** Use standard protocols where possible.

## Security

- **Least privilege per call.** Each tool call should see only the disks, directories, and permissions it needs.
- **Encrypt data in transit and at rest.** Use TLS and platform-managed keys by default.
- **Audit access.** Log who accessed what and when.

## Failure-mode checklist

- Runaway cost: are quotas and alerts in place?
- Region outage: can the design fail over or degrade?
- Tenant escape: are disks, networks, and credentials isolated?
- Vendor lock-in: can data be exported without a migration?
