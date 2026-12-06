#!/usr/bin/env python3
"""Validate a generated eval case file.

Usage:
    python .agents/define-evals/scripts/validate-eval.py <case-file>

Exit code 0 if the case is valid, 1 otherwise.
"""

import re
import sys
from pathlib import Path

REQUIRED_CASE_KEYS = {"id", "suite", "description", "target_type"}
VALID_TARGET_TYPES = {"skill", "workflow"}
VALID_GRADERS = {"script", "regex", "json_path", "file_exists", "exact_match", "llm_judge", "agent"}
GRADER_FIELDS = {
    "script": {"command"},
    "regex": {"source", "pattern"},
    "json_path": {"path", "json_path"},
    "file_exists": {"path"},
    "exact_match": {"source", "expected"},
    "llm_judge": {"rubric"},
    "agent": {"instruction"},
}
ALLOWED_VARS = {"pr_url", "branch", "run", "suite"}


def parse_frontmatter(text: str) -> dict:
    match = re.search(r"^---\n(.*?)\n---\n", text, re.DOTALL)
    if not match:
        return {}

    raw = match.group(1)
    data = {}
    current_list_key = None

    for line in raw.splitlines():
        stripped = line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        list_match = re.match(r"^-\s+(.+)$", line)
        if list_match and current_list_key:
            data.setdefault(current_list_key, []).append(list_match.group(1).strip().strip('"\''))
            continue

        kv_match = re.match(r"^(\w+):\s*(.*)$", line)
        if kv_match:
            key, value = kv_match.groups()
            value = value.strip().strip('"\'')
            if value == "":
                current_list_key = key
            else:
                data[key] = value
                current_list_key = None

    return data


def extract_assert_section(text: str) -> str:
    match = re.search(r"^## Assert\s*\n(.*?)(?:\n## |\Z)", text, re.DOTALL | re.MULTILINE)
    if not match:
        return ""
    return match.group(1)


def split_assertions(section: str) -> list[str]:
    blocks = []
    current = []
    for line in section.splitlines():
        if re.match(r"^-\s+id:\s*", line):
            if current:
                blocks.append("\n".join(current))
            current = [line]
        elif current:
            current.append(line)
    if current:
        blocks.append("\n".join(current))
    return blocks


def find_placeholders(text: str) -> set[str]:
    return set(re.findall(r"\{(\w+)\}", text))


def validate_case(path: Path) -> list[str]:
    errors = []
    text = path.read_text(encoding="utf-8")

    frontmatter = parse_frontmatter(text)
    missing = REQUIRED_CASE_KEYS - set(frontmatter.keys())
    if missing:
        errors.append(f"missing frontmatter keys: {', '.join(sorted(missing))}")

    if "target_type" in frontmatter and frontmatter["target_type"] not in VALID_TARGET_TYPES:
        errors.append(
            f"invalid target_type '{frontmatter.get('target_type')}'; must be one of "
            f"{VALID_TARGET_TYPES}"
        )

    assert_section = extract_assert_section(text)
    if not assert_section.strip():
        errors.append("missing or empty '## Assert' section")
        return errors

    blocks = split_assertions(assert_section)
    if not blocks:
        errors.append("no assertions found under '## Assert'")
        return errors

    seen_ids = set()
    for block in blocks:
        id_match = re.search(r"^-\s+id:\s*(\d+)", block, re.MULTILINE)
        if not id_match:
            errors.append(f"assertion missing integer id:\n{block[:200]}")
            continue

        aid = int(id_match.group(1))
        if aid in seen_ids:
            errors.append(f"duplicate assertion id {aid}")
        seen_ids.add(aid)

        if "description:" not in block:
            errors.append(f"assertion {aid} missing 'description'")

        grader_match = re.search(r"^\s+grader:\s*(\S+)", block, re.MULTILINE)
        if not grader_match:
            errors.append(f"assertion {aid} missing 'grader'")
            continue

        grader = grader_match.group(1)
        if grader not in VALID_GRADERS:
            errors.append(
                f"assertion {aid} has invalid grader '{grader}'; must be one of "
                f"{VALID_GRADERS}"
            )
            continue

        required = GRADER_FIELDS[grader]
        for field in required:
            if f"{field}:" not in block:
                errors.append(f"assertion {aid} (grader {grader}) missing required field '{field}'")

        placeholders = find_placeholders(block)
        bad = placeholders - ALLOWED_VARS
        if bad:
            errors.append(
                f"assertion {aid} uses disallowed placeholder(s): {', '.join(sorted(bad))}; "
                f"allowed: {', '.join(sorted(ALLOWED_VARS))}"
            )

    return errors


def main() -> int:
    if len(sys.argv) != 2:
        print(f"Usage: {sys.argv[0]} <case-file>", file=sys.stderr)
        return 1

    path = Path(sys.argv[1])
    if not path.is_file():
        print(f"file not found: {path}", file=sys.stderr)
        return 1

    errors = validate_case(path)
    if errors:
        print(f"{path} is invalid:")
        for err in errors:
            print(f"  - {err}")
        return 1

    print(f"{path} is valid")
    return 0


if __name__ == "__main__":
    sys.exit(main())
