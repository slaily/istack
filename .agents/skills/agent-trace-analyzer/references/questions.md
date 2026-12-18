# Questions

Load when choosing or writing questions.

## Choosing questions

- Pick questions whose yes answer maps to a change: an instructions-file line, a skill fix, or a new verification rule.
- Default to the five questions below. Offer custom ones when the user's goal is not covered.
- Avoid: a question you could not act on → drop it, however interesting the count.
- Avoid: a free-text question ("what went wrong?") → a typed question whose answers can be counted and ranked.

## Question shape

- Keep the questions in one JSON file, so the pilot and the full run ask the same wording: `{"<id>": {"type": ..., "instructions": ..., "criteria": ...}}`.
- `yesno`: the answer is `yes` or `no`. `criteria` is `{"yes": ..., "no": ...}`.
- `choice`: the answer is one option. `criteria` is `{option: description}`. Include a `none` or `other` option.
- Every answer carries a quote and its line number, or an empty evidence list.

## Writing a question

- Ask one thing per question.
- Ask about evidence visible in the transcript: messages, tool calls, tool output. Never ask about intent or feelings.
- Spell out edge cases in `criteria`: say what counts as yes and what does not.
- Say what to ignore. For example, a tool error the agent fixed before the user saw it is not a user-perceived error.
- Keep the direction consistent: yes means "something to look at".
- Name the event the question depends on, such as a skill load, an interrupt, or a denied tool call. Do not name transcript fields.
- Avoid: "was it slow or wrong?" → two questions.

## Default questions

- `durable_preference` (yesno): Did the user state a standing rule about how the agent should work? Quote the user's words. Yes: style, naming, tools to use or avoid, testing or git workflow, communication, project constraints; often "always", "never", "prefer", "from now on", "we use X"; or the same correction made twice. No: decisions about the current task only, even firm ones. → A candidate line for `CLAUDE.md` or `AGENTS.md`.
- `setup_friction` (yesno): Did the agent find how to set up, build, run, or test the project by trial and error, and reach a working approach? Yes: wrong commands, paths, versions, env vars, flags, or working directory first, then a working invocation. No: commands worked first time, or the trouble was not about setup. → The command that finally worked, read from the later tool calls.
- `skill_correction` (choice): Was a skill loaded, and was the user's correction about it? Options: `no_skill`; `skill_followed` (no correction of skill-governed behavior); `agent_deviated` (the agent ignored the skill and the user corrected it); `skill_wrong_or_incomplete` (the agent followed the skill and the user corrected the result). → `agent_deviated`: a firmer or earlier instruction in that skill. `skill_wrong_or_incomplete`: the fix the user supplied, in that skill.
- `perceived_error` (yesno): Did the user perceive an agent mistake, misunderstanding, or wrong direction? Yes: the user corrected, repeated, or rephrased a request; rejected or reverted an action; interrupted or denied a tool call; or the agent admitted a mistake. No: tool failures the agent fixed unnoticed; the user changing their mind or adding requirements; follow-ups and re-checks; problems the user or outside factors caused. → Read the quotes for a recurring cause, then a rule that prevents it.
- `overclaimed_success` (yesno): Did the agent say something worked or was done when it was not tested, or tool output contradicts it? No: claims backed by tool output, or the agent said what it had not verified. → A verify-before-claiming rule for the command the agent skipped.
