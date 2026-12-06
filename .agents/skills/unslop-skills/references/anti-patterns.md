# Skill anti-patterns

Common problems in skills and how to fix them.

## How to use this file

When you audit a skill and find one of these patterns, apply the matching fix.

## Universal fix principles

Use these whenever you edit a skill:

- **Imperative sentences.** Tell the agent what to do.
- **One idea per sentence.** The agent follows one instruction at a time.
- **Consistent terminology.** Use the same word for the same thing.
- **Active voice.** Say who does what.
- **No vague words.** Avoid *appropriate*, *properly*, *some*, *it*, *this*, *correctly*, *as needed*.

Relax these rules for **gotchas** and **trigger descriptions**, which need explicit ambiguity and natural phrasing.

## 1. Stating the obvious

The agent already knows how to code. Skills that restate general knowledge waste context.

**Bad:**
```markdown
PDF (Portable Document Format) files are a common file format...
```

**Better:**
```markdown
Use pdfplumber for text extraction. For scanned documents, fall back to pdf2image with pytesseract.
```

### Fix

Cut the explanation. Keep only what the agent wouldn't know. Then tighten the remaining text with STE-light: imperative voice, one idea per sentence, consistent terms, no vague words.

**Before:**
```markdown
PDF (Portable Document Format) files are a common file format. In order to extract text from a PDF file, it is necessary to use a library. The pdfplumber library is recommended because it handles most cases appropriately.
```

**After:**
```markdown
Use pdfplumber for text extraction. For scanned documents, fall back to pdf2image with pytesseract.
```

## 2. Bloated SKILL.md

Respect ~500 lines / ~5,000 tokens. Move detailed reference material to `references/` and tell the agent when to load each file.

**Bad:** One 1,200-line `SKILL.md` with every API error.

**Better:** `SKILL.md` says: "If the API returns a non-200 status, read `references/api-errors.md`."

### Fix

Extract long lists, schemas, error codes, or examples into `references/`. Replace the inline content with a pointer that says *when* to load the file.

## 3. Description is a summary, not a trigger

The description field decides whether the model loads the skill. It must describe *when to use it*.

**Bad:**
```yaml
description: A comprehensive tool for monitoring pull request status.
```

**Better:**
```yaml
description: Monitors a PR until it merges. Use when asked to babysit, watch CI, or make sure a PR lands.
```

### Fix

Rewrite the `description` to start with what the skill does, then list trigger phrases. Ask: "Would the model load this skill on the prompts the user actually says?"

## 4. No gotchas section

The highest-signal content is the list of environment-specific facts that defy assumptions. Every non-trivial skill should have a Gotchas section.

**Bad:** No gotchas.

**Better:**
```markdown
## Gotchas

- The `subscriptions` table is append-only. Use the row with the highest `version`, not the latest `created_at`.
- `request_id` in the gateway equals `trace_id` in billing.
- Staging returns 200 even when the Stripe webhook failed; check `payment_events` for truth.
```

### Fix

Add a `## Gotchas` section near the top of `SKILL.md`. Each gotcha must be concrete, project-specific, and correct a mistake the agent would actually make without it.

## 5. Too many equal options

Presenting multiple tools as equally valid forces the agent to guess. Pick a default.

**Bad:**
```markdown
You can use pypdf, pdfplumber, PyMuPDF, or pdf2image...
```

**Better:**
```markdown
Use pdfplumber for text extraction. For scanned PDFs requiring OCR, use pdf2image with pytesseract instead.
```

### Fix

Choose one default approach. Mention alternatives only as brief escape hatches, not equal options.

## 6. Railroading the agent

Overly prescriptive instructions prevent the agent from adapting. State goals and constraints, not every click and keystroke.

**Bad:**
```markdown
1. Run `git checkout -b fix-branch`
2. Run `git cherry-pick abc123`
3. Run `git push origin fix-branch`
```

**Better:**
```markdown
Cherry-pick the commit onto a clean branch. Resolve conflicts preserving intent. If it can't land cleanly, explain why.
```

### Fix

Replace step-by-step commands with the goal and constraints. Only be prescriptive for fragile sequences where order or exact commands matter.

## 7. Single-file skill

A skill is a folder, not just a markdown file. Use `references/`, `assets/`, and `scripts/` to keep `SKILL.md` focused.

**Bad:** One `SKILL.md` with all API signatures, templates, scripts, and examples inline.

**Better:**
```text
skill-name/
├── SKILL.md
├── references/
│   └── api.md
├── assets/
│   └── report-template.md
└── scripts/
    └── validate.py
```

### Fix

Move reference material to `references/`, output templates to `assets/`, and deterministic helpers to `scripts/`. Keep `SKILL.md` as the hub that points to each file with a trigger condition.

## 8. Specific answer instead of reusable method

Skills should teach the agent how to approach a class of problems, not what to produce for one instance.

**Bad:**
```markdown
Join `orders` to `customers` on `customer_id`, filter `region = 'EMEA'`, sum `amount`.
```

**Better:**
```markdown
1. Read `references/schema.yaml` to find relevant tables.
2. Join tables using the `_id` foreign key convention.
3. Apply user filters as WHERE clauses.
4. Aggregate numeric columns and format as a markdown table.
```

### Fix

Generalize the instruction into a reusable procedure. Include project-specific conventions and where to look them up.

## 9. Missing validation

For multi-step or destructive work, instruct the agent to validate before proceeding.

**Bad:** Edit, then declare success.

**Better:**
```markdown
1. Make your edits.
2. Run validation: `python scripts/validate.py output/`
3. If validation fails, fix the issues and run it again.
4. Only proceed when validation passes.
```

### Fix

Add a validation step. The validator can be a script, a reference checklist, or a self-check against a source of truth.

## 10. Scope creep

A skill that queries the database AND administers the database is trying to do too much. Split it.

**Bad:** One skill handles analytical queries, schema migrations, and user permissions.

**Better:** Three separate skills: `query-<db>`, `migrate-<db>`, and `manage-<db>-users`.

### Fix

Split the skill into coherent units. Each skill should encapsulate one class of work that composes with other skills.
