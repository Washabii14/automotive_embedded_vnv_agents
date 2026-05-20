# Mac setup — Cursor (development)

You develop prompts and tools on **Cursor (Mac)**; **Windows + VS Code + Copilot** is the production target.

## Rules

- Edit agent behavior in `prompts/agents/*.md` — not only in Cursor rules.
- After changing prompts, sync mentally with `.github/copilot-instructions.md` (same policies).
- `.cursor/rules/vnv-agents.mdc` should stay a thin pointer to `prompts/`.

## Test a prompt before Windows handoff

1. Open [examples/sample_srs.rst](../examples/sample_srs.rst).
2. Chat: `Follow prompts/agents/14-srs-testability-gateway.md`.
3. Open [examples/sample_testspec.md](../examples/sample_testspec.md).
4. Run: `python3 tools/trace_coverage.py -r examples/sample_srs.rst -t examples/sample_testspec.md`

## Python on Mac

```bash
python3 tools/extract_rst_ids.py examples/sample_srs.rst
python3 tools/trace_coverage.py -r examples/sample_srs.rst -t examples/sample_testspec.md
```

## Multi-root in Cursor

Add your real project folder alongside this repo (same as VS Code workspace pattern in [WINDOWS_SETUP.md](WINDOWS_SETUP.md)).
