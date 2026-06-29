# Production Loop Spec

How the agent pipeline turns a raw story into a finished, *unpublished* episode —
and why the human approval gate is load-bearing, not a formality.

---

## Design principle: produce on a loop, publish by hand

The loop runs end-to-end **up to the render**. Then it **stops** and waits for
a human (you) to approve. This is deliberate:

1. **Monetization safety.** YouTube's 2025 policy demonetizes mass-produced,
   unreviewed content. A human curation gate is the documented difference between
   "automated channel" (fine) and "spam farm" (terminated).
2. **Quality.** AI gen drifts — wrong character, broken text, a joke that didn't
   land. One human glance catches what no automated check will.
3. **Legal.** Final fictionalization sign-off happens with a human who knows the
   real Ferrol and can catch "wait, that's too close to real."

## The loop, stage by stage

```
┌─ 1. INTAKE ───────────────────────────────────────────────┐
│  Read STORIES.md → pick the next ⭐ raw story not yet done │
└───────────────────────────────────────────────────────────┘
              ↓
┌─ 2. FICTIONALIZE (agent) ─────────────────────────────────┐
│  Fill the worksheet. Scrub identifiers. Map to characters. │
│  Output: a shippable premise + the "so us / not me" check. │
└───────────────────────────────────────────────────────────┘
              ↓
┌─ 3. SCRIPT (agent) ───────────────────────────────────────┐
│  Beat sheet → narrator + dialogue, timecoded, ≤ target len │
└───────────────────────────────────────────────────────────┘
              ↓
┌─ 4. PACKAGE (agent) ──────────────────────────────────────┐
│  generate_titles → score_title (keep best ≥ threshold)     │
│  thumbnail concept; tags/keywords                          │
└───────────────────────────────────────────────────────────┘
              ↓
┌─ 5. VOICE (agent) ────────────────────────────────────────┐
│  voiceover_generate (locked narrator voiceId) → MP3        │
└───────────────────────────────────────────────────────────┘
              ↓
┌─ 6. VISUALS (agent) ──────────────────────────────────────┐
│  per shot: generate_video (anchors!) → job_poll            │
│  + generate_broll / motion_graphics for cards & buttons    │
│  + generate_thumbnail → score_thumbnail                    │
└───────────────────────────────────────────────────────────┘
              ↓
┌─ 7. ASSEMBLE (agent) ─────────────────────────────────────┐
│  compose: scenes + voiceover + music + overlays → MP4      │
└───────────────────────────────────────────────────────────┘
              ↓
        ╔═══════════════════════════════════════╗
        ║  ✋ 8. HUMAN GATE — APPROVE / REVISE   ║
        ║  Watch it. Check fiction firewall.     ║
        ║  Approve → publish.  Revise → re-loop. ║
        ╚═══════════════════════════════════════╝
              ↓
┌─ 9. PUBLISH (human) ──────────────────────────────────────┐
│  Upload, paste title/desc/tags, schedule. Log credits.     │
└───────────────────────────────────────────────────────────┘
```

## Batching strategy (cost & throughput)

- The loop is a **pipeline**: while episode A is rendering, episode B can be in
  scripting. Stages are independent per episode.
- **Cheap stages run freely** (script, titles, scoring). **Expensive stages
  (video gen) run only after the script is locked** — never regenerate video to
  fix a word you could fix in the script.
- Produce a **batch of N** episodes, then do **one human review session** over
  all N. Cheaper context-switching, more consistent quality bar.

## State tracking

Each episode folder carries its status in `episode.md` frontmatter:
`draft → fictionalized → scripted → voiced → composed → approved → published`.
A simple scan of statuses tells the loop what to work on next.

## What stays human, always

- Final approve/reject before publish.
- Adding raw stories to STORIES.md (the soul of the channel).
- Channel-level decisions: name, schedule, responding to comments, monetization.
- Any episode the fictionalization check flags as "too close to real."

## Failure handling

- Video gen fails → credits auto-refund on `job_poll`; retry with adjusted prompt.
- Character drift across shots → re-prompt with stricter anchors / reference frame.
- Title scores low → regenerate; don't ship below the score threshold.
