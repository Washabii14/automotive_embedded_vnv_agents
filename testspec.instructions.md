---
applyTo: "**/testspecs/**/*.md,**/*testspec*.md,**/*TestSpec*.md"
description: "Test specifications in Markdown traced to SRS"
---
# Test specifications (.md) — Copilot instructions

When editing **test specifications** in Markdown:

1. Use structure from [templates/testspec-template.md](templates/testspec-template.md).
2. Every test case must include `Traces: SRS-…` (one or more SRS IDs from `.rst`).
3. Follow [prompts/shared/md-testspec-conventions.md](prompts/shared/md-testspec-conventions.md).
4. For drafting from SRS, use [prompts/agents/31-testspec-draft.md](prompts/agents/31-testspec-draft.md).
5. For coverage checks, use [prompts/agents/32-testspec-coverage.md](prompts/agents/32-testspec-coverage.md).
6. Steps must be executable in a CANoe-style bench: name network, node, message/service, and observable expected result.
7. Separate **manual** steps from **automated (CAPL)** notes; do not claim a script exists unless provided.
