---
applyTo: "**/srs/**/*.rst,**/*srs*.rst,**/doc/**/srs/**/*.rst"
description: "SRS reStructuredText requirements — software testability for gateway"
---
# SRS (.rst) — Copilot instructions

When editing or reviewing **Software Requirements (SRS)** in reStructuredText:

1. Follow [prompts/agents/14-srs-testability-gateway.md](prompts/agents/14-srs-testability-gateway.md) unless the user specifies another agent.
2. Confirm parent **SysRS** trace fields are respected; flag SRS items with no test hook (signal, service, state, config, DTC, routing table row).
3. Gateway-specific: routing, NM, diagnostics, DoIP/SOME/IP, firewall, security, partial networking — call out missing bus/diagnostic observables.
4. Output review comments suitable for software architects and implementers; cite SRS IDs from RST directives.
5. Do not generate CAPL or implement code unless asked; focus on verifiability and test spec readiness.
