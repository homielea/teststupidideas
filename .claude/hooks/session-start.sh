#!/bin/bash
# SessionStart hook — Desperate Housewives of Ferrol
#
# This is a content-production project (markdown + vidIQ MCP tools), not a code
# project: there are no packages to install. Instead, this hook orients every
# fresh Claude Code on the web session by emitting the project's load-bearing
# rules, the production pipeline, and a live scan of episode pipeline status.
# SessionStart stdout is added to the session as context.
#
# Idempotent, non-interactive, read-only. Safe to run any number of times.
set -uo pipefail

PROJECT="${CLAUDE_PROJECT_DIR:-.}/housewives-ferrol"

# Nothing to orient if the project folder isn't present.
[ -d "$PROJECT" ] || exit 0

emit() { printf '%s\n' "$1"; }

emit "================================================================"
emit " PROJECT: The Desperate Housewives of Ferrol (AI series)"
emit "================================================================"
emit ""
emit "TWO LOAD-BEARING RULES -- do not break these:"
emit "  1. Agents PRODUCE, the human PUBLISHES. Never auto-upload."
emit "     The loop runs to the rendered MP4, then STOPS for human approval."
emit "  2. FICTIONALIZE everything. No real Ferrol person/place/business 1:1."
emit "     Composite characters, invented names, fictional Barrio das Bretemas."
emit ""
emit "PIPELINE:"
emit "  story -> fictionalize -> script -> title/SEO -> voice ->"
emit "  visuals -> compose -> [HUMAN GATE] -> publish"
emit ""
emit "KEY DOCS:"
emit "  - housewives-ferrol/README.md          (hub + the rules above)"
emit "  - housewives-ferrol/series-bible.md    (tone, world, style)"
emit "  - housewives-ferrol/characters.md      (cast + prompt anchors)"
emit "  - housewives-ferrol/STORIES.md         (raw life -> fiction firewall)"
emit "  - housewives-ferrol/production/loop-spec.md  (the agent loop)"
emit "  - housewives-ferrol/production/pipeline.md   (tools + credit costs)"
emit ""

# ---- Live episode pipeline scan ------------------------------------------
emit "EPISODE PIPELINE STATUS:"
found=0
for ep in "$PROJECT"/episodes/*/episode.md; do
  [ -e "$ep" ] || continue
  found=1
  dir="$(basename "$(dirname "$ep")")"
  title="$(grep -m1 -i 'Working title' "$ep" 2>/dev/null | sed -E 's/.*[Tt]itle:?\**[[:space:]]*//')"
  status="$(grep -m1 -i 'Status:' "$ep" 2>/dev/null | sed -E 's/.*Status:?\**[[:space:]]*//')"
  emit "  - ${dir}: ${title:-(untitled)} [${status:-unknown}]"
done
if [ "$found" -eq 0 ]; then
  emit "  (no episodes yet)"
  emit "  Next: add real stories to STORIES.md, then draft the pilot."
fi
emit ""
emit "ROADMAP: validate niche -> lock channel name -> pilot end-to-end ->"
emit "         wrap into agent loop -> launch + first 10 episodes"
emit "================================================================"

exit 0
