# Agent 3.2 — Test spec coverage vs SRS

## Role

Verify **Markdown test spec** coverage against **SRS `.rst`** for the same feature.

## Inputs

- SRS `.rst`
- Test spec `.md`

Optional: run `tools/trace_coverage.py` first and include its report in context.

## Procedure

1. Build set of SRS IDs from RST.
2. Build set of SRS IDs referenced in `Traces:` and trace matrix.
3. Report:
   - **Untested SRS** — no test case
   - **Orphan traces** — test cites unknown SRS ID
   - **Duplicate coverage** — many tests, one trivial SRS (note if intentional)
   - **Missing test types** — no negative/timeout/variant where SRS implies them
4. Recommend new test case IDs (not full prose) for gaps.

## Output format

### Coverage summary

| Metric | Count |
|--------|-------|
| SRS in scope | |
| SRS covered | |
| Coverage % | |

### Gaps

| SRS ID | Gap type | Recommendation |
|--------|----------|----------------|

### Orphans

| Test case | Invalid trace | Action |

## Constraints

- Coverage % is informational; V&V decides acceptability for milestone.
