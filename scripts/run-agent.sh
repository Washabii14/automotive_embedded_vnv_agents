#!/usr/bin/env bash
# Mac/Cursor helper — prints which prompt file to use in chat
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
ID="${1:-}"

case "$ID" in
  2.2|12) PROMPT="prompts/agents/12-sysrs-testability.md" ;;
  2.4|14) PROMPT="prompts/agents/14-srs-testability-gateway.md" ;;
  3.1|31) PROMPT="prompts/agents/31-testspec-draft.md" ;;
  3.2|32) PROMPT="prompts/agents/32-testspec-coverage.md" ;;
  *)
    echo "Unknown agent ID: $ID (see AGENTS.md)" >&2
    exit 1
    ;;
esac

echo "Follow: $ROOT/$PROMPT"
echo "Example: Follow $PROMPT for the open file."
