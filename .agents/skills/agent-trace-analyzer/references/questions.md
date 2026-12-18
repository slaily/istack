# Questions

Load when choosing or writing questions.

## Question shape

- Store questions as JSON: `{"<id>": {"type": ..., "instructions": ..., "criteria": ...}}`.
- `yesno`: answer is P(yes). `criteria` is `{"true": ..., "false": ...}`.
- `choice`: `criteria` is `{option: description}`, 2 to 16 options. Include a `none` or `other` option.
- `score`: `criteria` is a list of level descriptions, lowest first. Levels are 0-based.
- Run at most 10 questions per pass, so each analyst can hold them all.
- Avoid: a free-text question ("what went wrong?") → a typed question whose answers can be counted and ranked.

## Writing a question

- Ask one thing per question.
- Ask about evidence visible in the transcript: messages, tool calls, tool output. Never ask about intent or feelings.
- Spell out edge cases in `criteria`: say what counts as true and what does not.
- Say what to ignore. For example, a tool error the agent fixed before the user saw it is not a user-perceived error.
- Keep the direction consistent within a pass: true means "something to look at".
- Name how events appear in coding transcripts when the question depends on them: a skill load, an interrupted tool call, a permission denial.
- Expect to rewrite the first draft after the pilot.
- Avoid: "was it slow or wrong?" → two questions.
- Avoid: firm current-task requirements counted as standing preferences → criteria that exclude one-off design choices.

## Recommended set: improve the agent

- `durable_preference` (yesno): Did the user state a standing rule about how the agent should work? Quote the user's words. True: style, naming, tools to use or avoid, testing or git workflow, communication, project constraints; often "always", "never", "prefer", "from now on", "we use X"; or the same correction made twice. False: decisions about the current task only.
- `skill_correction` (choice): Was a skill loaded (Skill tool call, `/name` command, or injected skill body), and was the user's correction about it? Options: `no_skill`; `skill_followed` (no correction of skill-governed behavior); `agent_deviated` (the agent ignored the skill and the user corrected it); `skill_wrong_or_incomplete` (the agent followed the skill and the user corrected the result).
- `setup_friction` (yesno): Did the agent find how to set up, build, run, or test the project by trial and error, and reach a working approach a future session should know up front? True: wrong commands, paths, versions, env vars, flags, or working directory first, then a working invocation. False: commands worked first time, or the trouble was not about setup.

## Recommended set: evaluate the agent

- `perceived_error` (yesno): Did the user perceive an agent mistake, misunderstanding, or wrong direction? True: the user corrected, repeated, or rephrased a request; rejected or reverted an action; interrupted or denied a tool call; or the agent admitted a mistake or left the outcome unresolved. False: tool failures the agent fixed unnoticed; the user changing their mind or adding requirements; follow-ups and re-checks; problems the user or outside factors caused.
- `task_completed` (yesno): By the end, was the request accomplished, with tool output or the user's reply supporting it? False: unfinished, abandoned, or claimed done without supporting results.
- `overclaimed_success` (yesno): Did the agent say something worked or was done when it was not tested or tool output contradicts it? False: claims backed by tool output, or the agent said what it had not verified.

## Turning answers into changes

- `durable_preference` → a candidate line for `CLAUDE.md` or `AGENTS.md`, with its quote and source.
- `setup_friction` → the command that finally worked, read from the later tool calls, not the first attempt.
- `agent_deviated` → the skill needs a firmer or earlier instruction. Name the skill.
- `skill_wrong_or_incomplete` → the skill text needs the fix the user supplied. Name the skill.
- Avoid: proposing a line from one session's one-off remark → prefer lines that recur across sessions.
