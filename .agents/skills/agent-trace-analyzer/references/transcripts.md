# Transcripts

Load when scoping sessions or briefing analysts.

## Where they live

- Claude Code: `~/.claude/projects/<project-slug>/<session-id>.jsonl`, one JSON entry per line.
- Codex: `~/.codex/sessions/**/*.jsonl`.
- Analyze one source per pass. Report sources separately.
- The running session's id is in its transcript filename. Find it before scoping and exclude it.
- When the user points at an archive or a shared folder, list the contents, then extract into a new empty temp directory.
- Avoid: excluding the newest file as "the running session" → exclude by session id.

## Claude Code entries

- Most lines are bookkeeping (`api-request`, `mode`, `file-history-snapshot`, and others). Keep entries with `type` `user` or `assistant`, plus queued prompts below.
- Skip subagent transcripts: files under `<session-id>/subagents/`, and entries with `isSidechain: true`.
- Treat a `user` entry as harness text, not the user speaking, when `isMeta` is true or its text starts with `<task-notification>`, `<system-reminder>`, `<local-command-stdout>`, or `<local-command-caveat>`. Older transcripts carry no flags, so check the text prefix too.
- A `user` entry whose content is only `tool_result` blocks is tool output, not a user message.
- A meta entry starting with `Base directory for this skill` is an injected skill body. Label it as a skill load: `skill_correction` needs it.
- `[Request interrupted` marks a user interrupt. Count it as user signal.
- An `attachment` entry with `attachment.type: queued_command` and `commandMode: prompt` holds a message the user typed while the agent was busy. Count it as a user message, unless its `prompt` starts with a harness tag such as `<task-notification>`.
- Avoid: counting user-role entries as user messages → count only text the user typed, plus queued prompts and interrupts.

## Codex entries

- Keep `response_item` entries. Drop `developer` and `system` messages: they are scaffolding.
- Drop user messages that start with `<environment_context>`.
- Encrypted reasoning cannot be read. Use reasoning only when it contains plain text.

## Locations and size

- Cite evidence as `session · line · timestamp`, using the JSONL line number of the entry.
- Strip long tool output before handing a session to an analyst, but keep line numbers from the original file.
- Avoid: re-numbering lines after filtering → cite the original line so `sed -n '<line>p'` finds it.
