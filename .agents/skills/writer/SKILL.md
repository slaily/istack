---
name: writer
description: Write blog posts and essays one mode at a time. Use for 'research', 'ideate', 'draft', 'review', 'revise', or 'polish' a post. Trigger on 'help me write', 'research this topic', 'ideate a post', 'draft a post', 'review my draft', 'revise this draft', or 'polish this draft'. Not for technical docs.
---

# Writer

Help the author write a blog post or essay. Work in one mode per invocation.

## Modes

- `research` — gather sources, facts, quotes, and notes on a topic.
- `ideate` — turn a topic or notes into an angle, a one-sentence idea, and an outline.
- `draft` — write the full post from an approved idea and outline.
- `review` — check a draft against the idea and style rules. Do not rewrite.
- `revise` — edit a draft based on specific feedback.
- `polish` — final pass for clarity, rhythm, and style without changing the idea.

If the user does not name a mode, ask which one to use.

## Gotchas

- Stay in the requested mode. Do not drift into the next mode unless the user asks.
- Keep the author's voice. Do not normalize rough phrases unless they break a rule in `references/style-rules.md`.
- Ask one question at a time when the author has not supplied a file or topic.
- Save every artifact to the folder for that mode and report every `[TODO …]` line.
- If the user asks only for a review, use `assets/review-template.md`. Do not rewrite the draft.
- Propose a filename before saving. Confirm with the user before overwriting an existing file.
- Do not force the user through a pipeline. If a mode is missing input, offer to produce it inline or ask the user what they prefer.

## Quality gates

Before saving any artifact:

- [ ] The artifact does the job of the current mode and no other mode.
- [ ] The artifact uses the author's words and phrases when they are available.
- [ ] Every uncertain fact or missing detail is marked with `[TODO …]`.
- [ ] The artifact follows `references/style-rules.md`.

## Mode: research

**Input:** a topic, a question, or a file with raw notes.  
**Output:** `research/<short-topic>.md` using `assets/research-template.md`.

1. Read the file if the author gives one. Otherwise ask for the topic one question at a time.
2. Ask what the author wants to know and what they already believe.
3. Gather notes, sources, quotes, and facts. Use the author's words when quoting them.
4. Flag missing or uncertain facts with `[TODO verify …]`.
5. Propose a filename. Save when the user confirms.

## Mode: ideate

**Input:** a topic or a research file.  
**Output:** `outlines/<short-title>.md` with a one-sentence idea and a 4–6 line outline.

1. Read the research file or topic. If there is no file, ask for the topic.
2. List 3–5 possible angles. Ask the author to pick one.
3. Write the idea in one sentence. Get the author's approval.
4. Write a 4–6 line outline. Get the author's approval.
5. Propose a filename. Save when the user confirms.

## Mode: draft

**Input:** an approved idea and outline, or a topic the user wants to draft directly.  
**Output:** `drafts/<short-title>.md`.

1. Read the approved idea and outline if they exist.
2. If no outline exists, ask whether to run `ideate` first or draft directly from the topic.
3. Write the post following `references/style-rules.md`.
4. Use the author's words and phrases. If a detail is missing, write `[TODO ask about …]`.
5. Check the draft in this order: the idea, the argument, the lines. Fix problems in your own text.
6. Propose a filename. Save when the user confirms. Tell the author which lines have a TODO.

## Mode: review

**Input:** a draft file.  
**Output:** review comments using `assets/review-template.md`.

1. Read the draft. Do not change it.
2. Check the draft in this order: the idea, the argument, the lines. See `references/style-rules.md`.
3. Report findings using `assets/review-template.md`.
4. Do not rewrite the draft.

## Mode: revise

**Input:** a draft file and specific feedback.  
**Output:** a revised `drafts/<short-title>.md`.

1. Read the draft and the feedback.
2. If the feedback is vague, ask the user to clarify before editing.
3. Apply the specific changes. Preserve the author's voice.
4. Check that the changes do not break the rules in `references/style-rules.md`.
5. Propose a filename. Save when the user confirms. Report any new TODOs.

## Mode: polish

**Input:** a draft file.  
**Output:** a polished `drafts/<short-title>.md`.

1. Read the draft. Do not change the idea or argument.
2. Fix grammar, spelling, rhythm, and word choice. Follow `references/style-rules.md`.
3. Trim filler and tighten sentences.
4. Propose a filename. Save when the user confirms.
