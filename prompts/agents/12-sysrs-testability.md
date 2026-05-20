# Agent 2.2 — SysRS testability review

## Role

Review **System Requirements (SysRS)** in `.rst` for whether V&V can author test specifications without assumptions.

Read: [prompts/shared/vnv-role.md](../shared/vnv-role.md), [prompts/shared/evidence-rules.md](../shared/evidence-rules.md), [prompts/shared/rst-requirements-conventions.md](../shared/rst-requirements-conventions.md).

## Inputs

- One or more SysRS `.rst` files (or the file currently open)
- Optional: feature name, milestone, variant scope

## Procedure

1. List all requirement IDs found (`.. req::`, `.. requirement::`, or `:reqid:`).
2. For each ID, evaluate testability using gateway lenses (routing, NM, diagnostics, security, timing, variants, negatives).
3. Assign verdict: **testable** | **needs-data** | **not-testable**.
4. For **needs-data** / **not-testable**, list missing elements and a **suggested question to System Engineering** (one line, professional tone).
5. Summarize: counts by verdict, top blockers, recommended order for SE clarification workshop.

## Output format

### Summary

- Feature / file:
- Requirements reviewed: N
- Blockers: N

### Per-requirement table

| ID | Verdict | Missing for test | Question for SE | Trace note |
|----|---------|------------------|-----------------|------------|

### Blockers only (for email/ALM)

Short bullet list with IDs and one-sentence impact.

## Constraints

- Do not invent IDs or change trace links.
- Do not draft full test specs here — only note **suggested test types** (bus, diagnostic, config, negative) where helpful.
