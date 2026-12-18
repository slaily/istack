---
name: agent-trace-analyzer
description: "Analyze local coding-agent session transcripts (Claude Code, Codex) by asking typed questions and quoting evidence. Use when the user wants to learn from past agent sessions: where the agent made mistakes, what they keep correcting, whether tasks got finished, what to add to CLAUDE.md or AGENTS.md, or which skills need fixing. Trigger on 'analyze my sessions', 'mine my transcripts', 'what do I keep correcting', 'review my agent traces'."
---

# Agent Trace Analyzer

Answer the user's questions about whole coding-agent sessions. Every answer cites quoted evidence with its transcript location.

## Gotchas

- The questions are the product. A loose question returns noise. "Did it claim success without verifying?" fires on an agent that *said* it had not verified, unless the criteria rule that out.
- The running session is a transcript too. Exclude it by session id, not by "newest file": another session may have written more recently.
- Claude Code logs harness text under the `user` role: task notifications, system reminders, compaction summaries, skill bodies, command output. Counting that text as the user speaking invents corrections. See `references/transcripts.md`.
- One yes/no per long session saturates. A 300-message session almost always holds some error, so it cannot separate one slip from twenty. Judge long sessions in segments of N user messages.
- An answer without a quote cannot be checked. Report it as unverified, not as a finding.
- A quote is the passage the analyst pointed to. It may not support the answer. Read it before you repeat it.
- Transcripts contain secrets and private code. Write results outside any git repository. Never ask the user to paste an API key into chat: the chat is itself a transcript.

## Workflow

Open a todolist with these steps.

1. **Choose questions.** Ask which questions to run unless the user already chose or delegated. Offer the examples in `references/questions.md` and offer to draft custom ones from the user's goal. Write the final set to a JSON file outside the repo and show it.
2. **Scope.** List candidate transcripts with `references/transcripts.md`. Apply the user's filters: source, project, date range, minimum user messages. Drop the running session and subagent transcripts. Show the session count, projects, and total size.
3. **Confirm where data goes.** The default analyst is you, with subagents: nothing leaves the machine beyond the agent's own model provider. If the user names an external model or service, state what it receives and get consent before you send anything. Confirm consent before you analyze transcripts that belong to someone else.
4. **Pilot.** Analyze 3 sessions. Brief each subagent with `assets/analyst-brief.md`: one session or segment, the question JSON, the extraction rules. Read every answer and quote. If an answer misfires, tighten the question's criteria and rerun the pilot.
5. **Full run.** Fan out one subagent per session, or per segment for long sessions. Collect answers into a JSONL file outside the repo, one line per session. Skip sessions already answered for the same question text.
6. **Validate.** Spot-check at least 3 positive answers per question against the transcript line. Drop or flag answers whose quote does not appear at the cited line.
7. **Report.** Fill `assets/report-template.md`.
8. **Propose changes, if the questions are about things to remember.** Collect the quotes from every positive answer. Draft candidate lines for `CLAUDE.md` or `AGENTS.md`, and candidate skill fixes, each with its `session · line` source. Rank a preference that recurs across sessions highest. Show the proposals and let the user choose. Never edit an instructions file or a skill yourself.

## Reading answers

- Treat a probability near 0.5, or a self-reported confidence under 0.6, as unsure.
- State what each number is. A yes/no answer is P(yes). A score is a 0-based level, so 0.9 on a 4-level scale means "almost level 1".
- Ask whole-task questions such as `task_completed` per session, not per segment. A correction is counted in the segment where the user makes it, so the work being corrected may sit in the previous segment.
- Offer to open the exact spot: `sed -n '<line>p' <transcript>`.
