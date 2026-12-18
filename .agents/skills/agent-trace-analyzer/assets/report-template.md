# Trace analysis: <scope>

## Scope

- Source: <claude-code | codex>
- Sessions analyzed: <n> (<projects>, <date range>)
- Excluded: <running session id>, <n subagent transcripts>, <n below the minimum length>
- Analyst: <subagents | external service named by the user>
- Results file: <absolute path outside any repo>

## Counts

- `<question_id>`: <n yes> of <n> sessions, <n unverified>

## Ranked sessions

Ranked by yes answers to `<question_id>`.

- `<session id>` · <project> · <n yes answers> — <one-line gist>

## Evidence

### `<session id>`

- `<question_id>` = <yes | option>: "<quote>" — line <n> · <timestamp>

## Unsure or unverified

- `<session id>` · `<question_id>`: <no quote | quote not at cited line | quote does not support answer>

## Proposed changes

Proposals only. Nothing was edited.

- `<CLAUDE.md | AGENTS.md | skill name>`: <candidate line> — from <session · line>, seen in <n> sessions
