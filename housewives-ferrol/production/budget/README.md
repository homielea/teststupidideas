# Credit Budgeter

Price an episode before you spend a credit, and hard-stop runaway video
generation. Single source of truth for costs = [`../pipeline.md`](../pipeline.md),
transcribed once into [`cost-model.json`](./cost-model.json).

> **Estimate honesty:** text/research/voice/thumbnail/compose rates are exact
> (from pipeline.md). **Video per-model rates are estimates** — pipeline.md gives
> the formula (`seconds × modelRate × 20`) but not the rates. The pilot's job is
> to pin them: run a balance check before/after one real shot, then edit
> `cost-model.json → video.modelRates`.

## Files

| File | What it is |
|---|---|
| `cost-model.json` | Credit rates. Edit `video.modelRates` after the pilot. |
| `budget.json` | Your caps + guard settings. Tune freely. |
| `estimate.py` | CLI: price a plan, price a call, view/reset the session ledger. |
| `budget_guard.py` | The enforcement brain (used by the PreToolUse hook). |
| `costs.py` | Shared math both of the above import (so numbers never drift). |
| `ledger.json` | Auto-written session spend. Gitignored. |

## Estimate before you spend

```bash
cd housewives-ferrol/production/budget

# Price a whole episode from a plan file (see the schema below):
python3 estimate.py plan my-episode.json

# Price a single call:
python3 estimate.py call vidiq_generate_video --seconds 4 --model seedance --count 5

# Session ledger:
python3 estimate.py ledger      # show spend so far
python3 estimate.py reset       # clear it (start of a new work session)

# Balance-floor check needs a balance to compare against. After you run
# vidiq_balance, cache the number so the guard can use it:
python3 estimate.py set-balance 1200
```

### Plan schema

```json
{
  "episode": "01 - The War of the Stairs",
  "shots": [
    { "seconds": 4, "model": "veo-3.1", "count": 1 },
    { "seconds": 4, "model": "seedance", "count": 4 }
  ],
  "brollClips": 3,
  "voiceoverChars": 750,
  "titles": { "generate": true, "score": 3 },
  "thumbnail": { "generate": true, "score": true, "refine": 1 },
  "composeSeconds": 45
}
```

Pass a JSON **list** of these to price a whole batch at once.

## The hard-stop guard (optional, opt-in)

`budget_guard.py` reads a Claude Code PreToolUse hook payload on stdin and
**blocks** (exit 2) any guarded vidIQ call that would breach a cap in
`budget.json`, telling you how to override. It is **fail-open**: if anything
goes wrong it permits the call rather than bricking the pipeline.

Caps enforced (all in `budget.json`):

- **perEpisode** (default 200) — a single call bigger than this is stopped.
- **perSession** (default 500) — cumulative spend this session (see the ledger).
- **balanceFloor** (default 100) — needs a cached balance (`set-balance`).

### To enable the automatic guard

Add a `PreToolUse` hook to `.claude/settings.json`:

```json
"PreToolUse": [
  {
    "matcher": "mcp__.*__vidiq_(generate_video|generate_clips|generate_thumbnail|refine_thumbnail|voiceover_clone)",
    "hooks": [
      { "type": "command",
        "command": "$CLAUDE_PROJECT_DIR/.claude/hooks/budget-guard.sh" }
    ]
  }
]
```

…and drop this wrapper at `.claude/hooks/budget-guard.sh` (`chmod +x` it):

```bash
#!/bin/bash
set -uo pipefail
DIR="${CLAUDE_PROJECT_DIR:-.}/housewives-ferrol/production/budget"
PY="$(command -v python3 || command -v python || true)"
[ -z "$PY" ] && exit 0
[ -f "$DIR/budget_guard.py" ] || exit 0
exec "$PY" "$DIR/budget_guard.py"
```

### When the guard blocks a call

Either raise the relevant cap in `budget.json`, or wave the **next** call
through once:

```bash
touch housewives-ferrol/production/budget/.allow-once
```

Set `budget.json → guard.mode` to `"warn"` to flag breaches without blocking,
or `guard.enabled` to `false` to turn it off entirely.
