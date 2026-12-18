# Trace analysis: <scope>

## Scope

- Source: <claude-code | codex>
- Sessions analyzed: <n> (<projects>, <date range>)
- Excluded: <running session id>, <n subagent transcripts>, <n below the minimum length>
- Analyst: <subagents | external service named by the user>
- Results file: <absolute path outside any repo>

## Counts

- `<question_id>`: <n positive> of <n> sessions (mean <value>), <n unverified>

## Ranked sessions

Ranked by `<question_id>`.

- `<session id>` · <project> · <value> — <one-line gist>

## Evidence

### `<session id>`

- `<question_id>` = <value> (confidence <c>): "<quote>" — line <n> · <timestamp>

## Unsure or unverified

- `<session id>` · `<question_id>`: <near 0.5 | low confidence | no quote | quote does not support answer>

## Proposed changes

Proposals only. Nothing was edited.

- `<CLAUDE.md | AGENTS.md | skill name>`: <candidate line> — from <session · line>, seen in <n> sessions
