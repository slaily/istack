# Security report: <scope>

**Scope:** <diff base...HEAD | path | repo | design doc> · **Stack:** <languages, frameworks> · **Date:** <YYYY-MM-DD>

## Summary

<One sentence: the worst finding and whether the scope is safe to ship.>

- **critical:** <count>
- **high:** <count>
- **medium:** <count>

## Attack surface

- **Assets:** <ranked list>
- **Attackers:** <who, with what starting access>
- **Entry points:** <routes, consumers, webhooks, tool calls, CI triggers>
- **Trust boundaries:** <where privilege, tenant, or network zone changes>
- **LLM components:** <component: private data / untrusted content / channel out, and which leg is removed>

## Findings

### <ID>. <Title>: <vulnerability class>

- **Severity:** <critical | high | medium>
- **Location:** `<file:line>`
- **Path:** `<entry point file:line>` → `<hop file:line>` → `<sink file:line>`
- **Attack:** <Who sends what, and what they get.>
- **Proof:** <Test name, payload, or numbered steps. Say whether you ran it.>
- **Fix:** <The control, where it goes, and what it rejects.>

## Notes

- <Dangerous pattern with no proven path, and what blocked proof.>

## Not checked

- <Areas, files, runtime config, or infrastructure outside the scope.>
