# Analyst brief

Fill the placeholders and pass this brief to one subagent per session or segment.

---

Analyze one coding-agent transcript and answer each question below.

- Transcript: `<absolute path>`, lines `<start>`–`<end>` (whole file if blank).
- Source: `<claude-code | codex>`.
- Questions: `<absolute path to questions JSON>`.

Rules:

- Read only the transcript and the questions file. Do not edit any file except your output.
- Apply the extraction rules in `<absolute path to references/transcripts.md>`. Harness text under the `user` role is not the user speaking.
- Answer each question literally against its `criteria`.
- For every answer, quote the exact passage that supports it, with its JSONL line number and timestamp. If no passage supports the answer, return an empty evidence list. Never invent a quote.
- Report your confidence from 0 to 1.

Write one JSON line to `<absolute output path>`:

```json
{"session": "<id>", "segment": "<start>-<end>", "answers": {"<question_id>": {"value": <P(yes) | option | level>, "confidence": <0-1>, "evidence": [{"line": <n>, "timestamp": "<ts>", "role": "<user|assistant|tool>", "quote": "<exact text>"}]}}}
```
