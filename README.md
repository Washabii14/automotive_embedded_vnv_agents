# Automotive Embedded V&V Agents

Support agents for Central Gateway (and related) verification & validation workflows.

- **Authoring (Mac):** Cursor with rules in `.cursor/rules/`
- **Production (Windows):** VS Code + GitHub Copilot
- **Requirements docs:** SysRS / SRS as reStructuredText (`.rst`, docs-as-code)
- **Test specifications:** Markdown (`.md`)

## Quick start (Windows)

1. Clone this repo (or add it as a submodule next to your project).
2. Install [VS Code](https://code.visualstudio.com/), [GitHub Copilot](https://marketplace.visualstudio.com/items?itemName=GitHub.copilot), and Python 3.11+.
3. Read [docs/WINDOWS_SETUP.md](docs/WINDOWS_SETUP.md).
4. Open [AGENTS.md](AGENTS.md) and pick an agent for your current phase.
5. In Copilot Chat, reference the prompt file, e.g. `@prompts/agents/12-sysrs-testability.md`.

## Repository layout

| Path | Purpose |
|------|---------|
| `prompts/agents/` | Agent playbooks (single source of truth) |
| `prompts/shared/` | Role, evidence rules, RST/MD conventions |
| `templates/` | Test spec and review templates |
| `tools/` | Cross-platform Python helpers (trace/coverage) |
| `.github/copilot-instructions.md` | Always-on Copilot context |
| `*.instructions.md` | File-type-specific Copilot rules |
| `.vscode/` | Tasks and recommended extensions |

## Formats

- **SysRS / SRS:** `.rst` under your project’s `doc/` tree (see [prompts/shared/rst-requirements-conventions.md](prompts/shared/rst-requirements-conventions.md)).
- **Test specs:** `.md` under `testspecs/` (see [templates/testspec-template.md](templates/testspec-template.md)).
