# Agentic-system principles

Use this file when the design involves autonomous agents, tool-calling loops, sandboxes, or workspaces shared between model turns.

## When to build an agent

- Use an agent when the path is unclear and the model must decide what to do next.
- Use a workflow when the steps are predictable. Workflows are easier to test, cheaper, and fail more cleanly.
- Start simple. Add autonomy only after a deterministic workflow proves insufficient.

## Architecture

- **Separate harness from tools.** Run the agent loop as ordinary multi-tenant code. Send only tool calls into isolated compute.
- **Pay for the command, not the session.** Agent sessions spend most of their time waiting. Serverless per-call compute matches the workload.
- **The sandbox is disposable; the workspace is not.** Sandboxes stop, move, or retire. The workspace must survive them.

## Compute model

- Default to serverless per-call execution for bash, read, write, and edit tools.
- Use long-lived sandboxes only for:
  - Self-modifying agents.
  - Long-running services or dev servers.
  - Continuous compute that exceeds the per-call limit.
- Each call starts fresh. Environment variables, working directory, and processes do not carry over automatically.
- For durable agents that survive process restarts, model the run as a state machine with checkpoints. A phase ends by committing its state; after a restart it resumes from that checkpoint.

## Storage requirements

A workspace for agents needs:

1. Survive a lost machine.
2. Local-disk speed on thousands of small files.
3. Reachability from any machine that runs a tool call.
4. Cheap forks for parallel attempts.
5. Low cost while idle.
6. Full POSIX semantics: atomic rename, byte-offset writes, symlinks, hard links, permission bits.

## Durability and recovery

- **Commit before showing.** A model turn, tool result, or state change should be durable before anything observes it. A crash must resume from the last commit, not the last screen update.
- Store the transcript, tasks, and documents together in one atomic commit line. Nothing visible is outside the commit.
- Use immutable entries and never reuse IDs after a committed write.
- Deduplicate submissions with stable request IDs. A retried request returns the same submission.
- Use sleeping tasks for delays, not in-process timers. The sleep deadline is stored and survives process eviction.
- On edge platforms, arm a wake alarm before any call that can start work. A missing alarm strands the task.
- Offer read-only observers that can view state without running tasks or mutating storage.

## Consistency and caching

- Committed writes must be strongly read-after-write for the next tool call and the harness.
- Client caches speed up reads but hide new files from other machines. Provide explicit invalidation when needed.
- Delegated checkouts let one machine answer locally while the authoritative copy stays remote and replicated.

## Tools and prompts

- Design tools for the model, not for the user. Each tool should have a single purpose, typed parameters, and structured output.
- Keep the system prompt short. Give the model rules, not example transcripts.
- Limit tools to 10–15 per turn. Larger tool sets increase latency and degrade model decisions.
- Return the outcome and relevant identifiers in tool results. Do not return raw logs, stack traces, or secrets.

## Telemetry and privacy

- Log IDs and metadata, never prompts, tool arguments, or tool results.
- Attribute requests to the calling app so providers can identify traffic origin.
- Use telemetry spans that carry task and phase IDs without message content.

## Failure-mode checklist

- Host loss: are writes replicated before `fsync()` returns?
- Process crash mid-turn: does the run resume from the last commit?
- Duplicate submission: can the same request be submitted twice?
- Lost alarm or wake: does a sleeping task ever resume?
- Concurrent agents: what happens when two tool calls write the same file?
- Runaway agent: is there a per-call timeout, cost cap, and output limit?
- Idle cost: is the workspace billed by bytes stored or by a running machine?
- Sensitive data in telemetry: do logs or traces contain prompts, arguments, or results?
