# Evidence and traceability rules (shared)

## Citation rules

Every finding, question, or test case must be traceable:

| Source | Cite as |
|--------|---------|
| SysRS / SRS `.rst` | Requirement ID from `.. req::` / `.. requirement::` or explicit `:id:` field; include section title if helpful |
| Test spec `.md` | `TC-…` heading or test case ID in metadata table |
| Customer doc | Document name + section/page/row (if known); mark as **customer** not **project** ID |

## Verdict vocabulary (SysRS / SRS)

- **testable** — V&V can write preconditions, steps, and pass/fail without assumptions.
- **needs-data** — Testable in principle but missing one or more of: stimulus, observable, timing, variant, environment, negative case.
- **not-testable** — Subjective, unbounded, or implementation-only with no observable behavior.

## Severity (review comments)

- **blocker** — Test spec cannot be written or executed.
- **major** — Test spec possible but high risk of wrong test or audit finding.
- **minor** — Clarity/style; does not block draft test spec.

## Do not

- Invent CRS/SysRS/SRS IDs or rename IDs without user instruction.
- Mark customer requirements as "implemented" or "passed."
- Replace formal review records — output supplements V&V's official tools (DOORS, Polarion, etc.).
