# SysRS / SRS — reStructuredText conventions

Projects using **docs-as-code** typically store SysRS and SRS as `.rst` built with Sphinx or similar.

## Expected RST patterns

Adapt to your project if templates differ; agents should recognize these common forms:

### Requirement directive (preferred)

```rst
.. req:: SYS-GW-0123
   :status: approved
   :tracesto: CRS-0042
   :feature: PartialNetworking

   When partial network ``PN12`` is requested, the gateway shall ...
```

Also accept `.. requirement::` as an alias.

### Explicit ID field

```rst
:reqid: SRS-GW-0456
:tracesto: SYS-GW-0123
```

### Section-based (legacy)

A section title may carry the ID: `SYS-GW-0123 — Partial network activation`

Agents should extract IDs with tools (`tools/extract_rst_ids.py`) or by reading directives first.

## V&V review fields to look for

For each requirement block, check presence (in RST body or metadata):

| Field | Why V&V needs it |
|-------|------------------|
| Trace to parent (CRS / SysRS) | Coverage and audit |
| Preconditions / configuration | Test setup |
| Stimulus (trigger) | Test steps |
| Observable behavior | Pass/fail criteria |
| Timing / timeout | Realistic bench execution |
| Variants / build options | Test matrix |
| Negative / fault behavior | Missing in many drafts |
| Dependencies (other features, ECUs) | Integration test scope |

## Editing policy

- **Review mode:** Comment in chat tables; suggest RST snippets only when the user asks to edit the file.
- **Preserve IDs:** Never renumber requirements in agent output.
- **Sphinx roles:** Do not break ``literal``, `:ref:`, or intersphinx links when proposing text.

## Suggested project layout

```text
doc/
  sysrs/
    index.rst
    gw_routing.rst
  srs/
    index.rst
    gw_routing_srs.rst
testspecs/
  gw_routing.md
```

Point Copilot at the concrete paths the user has open.
