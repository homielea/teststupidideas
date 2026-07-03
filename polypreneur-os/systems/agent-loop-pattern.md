# The Agent-Loop Pattern

Every project in PolyPreneur OS runs on the **same shape**, generalized from the
`housewives-ferrol` production loop. Learn it once, reuse it everywhere. That
reuse *is* the OS.

```
  INTAKE → [ agent produces, stage by stage ] → ✋ HUMAN GATE → SHIP
     ↑                                                            │
     └──────────────── revise & re-loop ◀─────────────────────────┘
```

## The three laws (break these and the loop rots)

### Law 1 — Agents produce, the human ships
The loop runs autonomously *up to the last reversible step*, then **stops** and
waits for you. Nothing goes public — no upload, no send, no deploy, no `git
push` to `main` — without a human hand on it. This is what separates
"leveraged operator" from "spam farm on autopilot," and it's the same reason
`housewives-ferrol` demands a human gate before YouTube.

### Law 2 — Cheap stages run free; expensive stages run last
Order every pipeline so the **cheap, reversible** work (thinking, drafting,
scoring, outlining) happens *before* the **expensive, hard-to-undo** work
(video gen, paid API calls, sending). Never regenerate a $2 render to fix a word
you could've fixed in a free draft.

### Law 3 — State lives in files, not in your head
Each work item carries its status in frontmatter
(`draft → … → approved → shipped`). A glance at the folder tells the loop — and
you — what to do next. No status = no loop.

## The reusable stage skeleton

Copy and specialize per project:

| # | Stage | Cost | Who |
|---|-------|------|-----|
| 1 | **Intake** — pick the next item, load context | free | agent |
| 2 | **Draft** — the core creative/logic work | free | agent |
| 3 | **Package** — titles, metadata, framing, SEO | cheap | agent |
| 4 | **Render** — the expensive irreversible generation | 💰 | agent |
| 5 | **Assemble** — combine into the final artifact | cheap | agent |
| 6 | **✋ Gate** — human watches / reads / tests, approves | — | **you** |
| 7 | **Ship** — publish / send / deploy | — | **you** |

## Batching (the throughput trick)

Run it as a **pipeline, not a queue**: while item A renders, item B drafts.
Then do **one human-review session** over a whole batch instead of gating one at
a time — cheaper context-switching, more consistent taste. This is how you turn
a limited premium-model window into a *backlog* instead of a single artifact.
