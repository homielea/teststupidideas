# PolyPreneur OS

The operating system for someone running **many bets at once** — creative
projects, micro-SaaS, content engines — without letting them collapse into
half-built chaos.

It is not an app. It is a **repo you think inside of**: capture ideas, score
them honestly, promote only the winners into real projects, and run every
project on the same battle-tested agent loops instead of reinventing the wheel
each time.

> **Status:** 🟢 v0.1 — vault + systems seeded. Ready to use.
> **Owner:** you (human). **Operators:** AI agents, on a leash.

---

## The one belief this is built on

> You don't have an *ideas* problem. You have a **focus and finishing**
> problem. The bottleneck is never the next idea — it's deciding which idea
> deserves your finite attention, and having a repeatable machine to finish it.

So this OS optimizes for two things only: **honest triage** and **repeatable
execution.**

---

## How it's laid out

```
polypreneur-os/
├── README.md                     ← you are here
├── VAULT.md                      ← the master idea list, scored & ranked
├── ideas/
│   ├── _TEMPLATE.md              ← copy this to capture a new idea
│   ├── housewives-ferrol.md      ← PROMOTED → active project
│   ├── polypreneur-os.md         ← this OS, scored against itself
│   ├── postiz-clone.md           ← social scheduler replica
│   └── blotato-clone.md          ← content-repurposer replica
└── systems/
    ├── idea-scoring.md           ← the PELES rubric (how ideas get ranked)
    ├── agent-loop-pattern.md     ← the reusable produce→gate→ship loop
    └── fable-window-playbook.md  ← how to spend a limited premium-model window
```

## How you actually use it

1. **Capture** — new idea? Copy `ideas/_TEMPLATE.md`, fill it, add a row to
   `VAULT.md`. Two minutes. Do it every time, even for bad ideas — the vault's
   value is in comparing.
2. **Score** — rate it with the [PELES rubric](./systems/idea-scoring.md). The
   score is a *conversation starter*, not a verdict.
3. **Triage** — once a week, look at `VAULT.md`. Promote **at most one** idea to
   `active`. Everything else stays `parked`. Focus is a subtraction game.
4. **Execute** — every promoted idea runs on the
   [agent-loop pattern](./systems/agent-loop-pattern.md): agents produce, you
   approve, then it ships. No auto-publishing, ever.

## The rule that keeps this from becoming another graveyard

**One `active` project at a time.** (Content engines like housewives-ferrol,
which run on a produce-and-bank loop, can idle in the background — but only one
thing gets your *building* attention.) If everything is a priority, nothing is.
