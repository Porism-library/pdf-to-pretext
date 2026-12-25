#!/bin/bash
# Print the header every transcription's notes.md begins with.  The model id is what the
# session knows about itself; pass it as the argument.
# Usage: run-header.sh <model-id>
#
# The agent line names the program running the session and its version.  It is found from
# the environment each agent sets for the commands it runs (Claude Code: CLAUDECODE; Codex:
# CODEX_VERSION, CODEX_THREAD_ID or CODEX_SANDBOX); SCAN_TO_PRETEXT_AGENT, set to "claude" or
# "codex", overrides it.  When no agent can be told, the line says unknown rather than guess.
set -eu
. "$(dirname "$0")/pretext-location.sh"
require_pretext
agent=${SCAN_TO_PRETEXT_AGENT:-}
if [ -z "$agent" ]; then
    if [ -n "${CLAUDECODE:-}" ]; then
        agent=claude
    elif [ -n "${CODEX_VERSION:-}${CODEX_THREAD_ID:-}${CODEX_SANDBOX:-}" ]; then
        agent=codex
    fi
fi
case "$agent" in
    claude) agent_line="Claude Code $(claude --version 2>/dev/null | awk '{print $1}' || true)" ;;
    codex) agent_line="Codex ${CODEX_VERSION:-$(codex --version 2>/dev/null | awk '{print $NF}' || true)}" ;;
    *) agent_line="unknown (set SCAN_TO_PRETEXT_AGENT to claude or codex)" ;;
esac
echo "date: $(date +%Y-%m-%d)"
echo "model: $1"
echo "agent: ${agent_line% }"
echo "pretext commit: $(git -C "$PRETEXT_HOME" rev-parse --short HEAD) ($(git -C "$PRETEXT_HOME" log -1 --format=%cd --date=short))"
