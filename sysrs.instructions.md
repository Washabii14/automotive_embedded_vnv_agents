---
applyTo: "**/sysrs/**/*.rst,**/*sysrs*.rst,**/doc/**/sysrs/**/*.rst"
description: "SysRS reStructuredText requirements — V&V testability review"
---
# SysRS (.rst) — Copilot instructions

When editing or reviewing **System Requirements (SysRS)** in reStructuredText:

1. Follow [prompts/agents/12-sysrs-testability.md](prompts/agents/12-sysrs-testability.md) unless the user specifies another agent.
2. Apply [prompts/shared/rst-requirements-conventions.md](prompts/shared/rst-requirements-conventions.md) for ID and directive parsing.
3. Evaluate each requirement for whether V&V can author a **test spec** without guessing: stimuli, observables, timing, variants, environment, negative cases.
4. Do not change requirement meaning; suggest clarifications as review comments, not silent rewrites.
5. Prefer tables for testability verdicts; link each row to the RST `.. req::` ID or section anchor.
