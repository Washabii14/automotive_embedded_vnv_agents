# Windows setup — VS Code + GitHub Copilot

## Prerequisites

1. **Windows 10/11** (corporate machine is typical for CANoe).
2. **Visual Studio Code** — https://code.visualstudio.com/
3. **GitHub Copilot** and **GitHub Copilot Chat** extensions (see `.vscode/extensions.json`).
4. **Python 3.11+** — https://www.python.org/downloads/ (check “Add python.exe to PATH” or use `py` launcher).

## Install this repo

```powershell
git clone <your-remote> automotive_embedded_vnv_agents
cd automotive_embedded_vnv_agents
code .
```

Accept recommended extensions when VS Code prompts.

## Use with your real project

**Option A — Multi-root workspace (recommended)**

1. File → Add Folder to Workspace → your gateway project (contains `doc/sysrs`, `doc/srs`, `testspecs`).
2. Add Folder → this `automotive_embedded_vnv_agents` repo.
3. File → Save Workspace As → `gateway-vnv.code-workspace`.

Copilot sees both folders; open SRS `.rst` from the project and chat with agents from the agents repo.

**Option B — Submodule**

```powershell
cd C:\path\to\your-gateway-project
git submodule add <agents-repo-url> tools/vnv-agents
```

Reference prompts as `tools/vnv-agents/prompts/agents/12-sysrs-testability.md`.

## Copilot chat patterns

| Task | Action |
|------|--------|
| SysRS testability | Open `doc/.../feature.rst` → Chat: `Follow prompts/agents/12-sysrs-testability.md` |
| SRS testability | Open SRS `.rst` → agent **14** |
| Draft test spec | Attach SRS `.rst` + `Follow prompts/agents/31-testspec-draft.md` → save to `testspecs/feature.md` |
| Coverage | Run task **V&V: Trace coverage** → attach output → agent **32** |

File-based instructions (`sysrs.instructions.md`, `srs.instructions.md`, `testspec.instructions.md`) apply automatically when matching paths are open.

## Tasks (Terminal → Run Task)

- **V&V: Extract RST requirement IDs** — active `.rst` editor
- **V&V: Trace coverage** — prompts for SRS path and test spec `.md`

```powershell
py -3 tools\trace_coverage.py -r ..\doc\srs\gw_routing.rst -t ..\testspecs\gw_routing.md
```

## Paths and CANoe

Set your bench paths in the **project** repo, not here. Example user settings in the gateway workspace:

```json
"vnv.canoeInstall": "C:\\Program Files\\Vector CANoe 17\\CANoe64.exe"
```

## Offline / OEM data

- Keep customer PDFs and matrices in the project repo; Copilot uses local context only.
- Use `examples/` in this repo for **anonymized** samples only.

## Troubleshooting

| Issue | Fix |
|-------|-----|
| Copilot ignores instructions | Confirm `.github/copilot-instructions.md` is in workspace root; reload window |
| `py` not found | Install Python; try `python` instead of `py` in tasks |
| RST IDs not detected | Align RST to `.. req:: ID` format in [rst-requirements-conventions.md](../prompts/shared/rst-requirements-conventions.md) |
