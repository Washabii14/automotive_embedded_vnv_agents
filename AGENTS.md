# V&V Agent Index

Use these agents from **VS Code + GitHub Copilot** (Windows) or **Cursor** (Mac).  
Always attach the relevant `.rst` or `.md` files (or a redacted excerpt). Human approval is required before customer or milestone sign-off.

## Phase 1 — Customer / elicitation

| ID | Agent | Prompt file |
|----|-------|-------------|
| 1.1 | Document ingest & index | [prompts/agents/01-ingest-index.md](prompts/agents/01-ingest-index.md) |
| 1.2 | CRS completeness review | [prompts/agents/02-crs-completeness.md](prompts/agents/02-crs-completeness.md) |
| 1.3 | Elicitation / clarification questions | [prompts/agents/03-elicitation-questions.md](prompts/agents/03-elicitation-questions.md) |

## Phase 2 — SysRS / SRS (`.rst`)

| ID | Agent | Prompt file |
|----|-------|-------------|
| 2.1 | CRS → SysRS coverage | [prompts/agents/11-crs-sysrs-coverage.md](prompts/agents/11-crs-sysrs-coverage.md) |
| 2.2 | **SysRS testability review** | [prompts/agents/12-sysrs-testability.md](prompts/agents/12-sysrs-testability.md) |
| 2.3 | SysRS → SRS alignment | [prompts/agents/13-sysrs-srs-alignment.md](prompts/agents/13-sysrs-srs-alignment.md) |
| 2.4 | **SRS testability (gateway)** | [prompts/agents/14-srs-testability-gateway.md](prompts/agents/14-srs-testability-gateway.md) |
| 2.5 | Review comment pack for SE/SWE | [prompts/agents/15-review-comments.md](prompts/agents/15-review-comments.md) |
| 2.6 | Test-design readiness gate | [prompts/agents/16-readiness-gate.md](prompts/agents/16-readiness-gate.md) |

**Copilot tip:** Open the `.rst` file, then chat: `Follow prompts/agents/12-sysrs-testability.md for this file.`

## Phase 3 — Test specifications (`.md`)

| ID | Agent | Prompt file |
|----|-------|-------------|
| 3.1 | **Test spec draft** | [prompts/agents/31-testspec-draft.md](prompts/agents/31-testspec-draft.md) |
| 3.2 | **Coverage vs SRS** | [prompts/agents/32-testspec-coverage.md](prompts/agents/32-testspec-coverage.md) |
| 3.3 | Test spec quality review | [prompts/agents/33-testspec-quality.md](prompts/agents/33-testspec-quality.md) |
| 3.4 | Review closure | [prompts/agents/34-review-closure.md](prompts/agents/34-review-closure.md) |

## Phase 4 — CANoe / execution

| ID | Agent | Prompt file |
|----|-------|-------------|
| 4.3 | CAPL script scaffold | [prompts/agents/43-capl-scaffold.md](prompts/agents/43-capl-scaffold.md) |
| 4.4 | Spec ↔ script trace | [prompts/agents/44-spec-script-trace.md](prompts/agents/44-spec-script-trace.md) |
| 4.5 | Execution triage | [prompts/agents/45-execution-triage.md](prompts/agents/45-execution-triage.md) |

## CLI helpers (optional before/after chat)

```powershell
py -3.11 tools/trace_coverage.py --requirements path/to/srs.rst --testspec path/to/testspecs/feature.md
py -3.11 tools/extract_rst_ids.py path/to/sysrs.rst
```

## Shared context

- [prompts/shared/vnv-role.md](prompts/shared/vnv-role.md)
- [prompts/shared/evidence-rules.md](prompts/shared/evidence-rules.md)
- [prompts/shared/rst-requirements-conventions.md](prompts/shared/rst-requirements-conventions.md)
- [prompts/shared/md-testspec-conventions.md](prompts/shared/md-testspec-conventions.md)
