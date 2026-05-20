# Test specification — Markdown conventions

Test specs live as **`.md`** files, separate from Sphinx `.rst` requirements.

## File naming

- `testspecs/<feature>/<feature>.md` or `testspecs/<feature>_testspec.md`
- One feature per file unless the user defines a suite file

## Test case structure

Use [templates/testspec-template.md](../../templates/testspec-template.md):

- Metadata table: Feature, Owner, Status, Reviewers
- `## TC-<feature>-<nnn>` per case
- **Traces:** line listing SRS IDs (comma-separated)
- **Type:** manual | automated | hybrid
- Numbered steps and explicit **Expected result** per step or at end

## ID conventions

| Element | Pattern | Example |
|---------|---------|---------|
| Test case | `TC-<FEATURE>-<nnn>` | `TC-GWROUTING-001` |
| Trace target | SRS IDs from `.rst` | `SRS-GW-0456` |

## Traceability

- Each SRS ID in scope for the feature should appear in at least one `Traces:` line unless marked **not applicable** with rationale in a trace matrix section.
- Optional section `## Trace matrix` — table `SRS ID | Test case IDs | Notes`

## CANoe alignment

- **Preconditions:** networks started, simulated ECUs, config set (e.g. variant coding path).
- **Steps:** Use exact message/service names from project nomenclature when known; otherwise tag `[TBD-nomenclature]`.
- **Automated:** Subsection `### CAPL notes` for intended script module / test group name — not a full implementation unless requested via agent 4.3.

## Review status

Use metadata `Status: draft | in-review | approved` — agents do not set **approved** unless the user explicitly requests it.
