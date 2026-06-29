# Pipeline — tools, costs, and call patterns

Maps each production stage to the exact vidIQ tools, their credit costs, and how
to call them. Costs are per the tool definitions; treat as current-as-of-build
and re-check `vidiq_balance` before big runs.

> **Credit discipline:** research + text stages are cheap (0–5 cr). Video
> generation is the cost center (scales with seconds × model rate × 20). Lock the
> script and shot list *before* spending a single video credit.

---

## Stage 0 — Validate the niche (one-time, cheap)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_channel_search` | ~ | Find comparable comedy/animation channels (ES + global), gauge size & growth |
| `vidiq_keyword_research` | ~ | Demand for the topics/titles we plan to use |
| `vidiq_outliers` | ~ | Over-performing videos in the niche to reverse-engineer hooks |
| `vidiq_trending_videos` | 5 | What's hot in short-form comedy right now |

## Stage 1 — Story & script (free)

Done by Claude in-repo. No vidIQ cost. Output: `episode.md` script + shot list.

## Stage 2 — Title & SEO (cheap)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_generate_titles` | 5 | 5–10 candidates from the logline/script |
| `vidiq_score_title` | 5 ea | Score candidates; keep best above threshold |

Pattern: generate → score top 3 → pick winner. ~15–20 cr per episode.

## Stage 3 — Voiceover (medium)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_voiceover_list_voices` | 0 | Pick + lock the narrator voice once |
| `vidiq_voiceover_generate` | 14 / 1000 chars | Render narration MP3 |
| `vidiq_voiceover_clone` | 50 | (Optional) clone a signature narrator voice once |

A 45s script ≈ ~600–800 chars ≈ **14 cr/episode**. Lock ONE `voiceId` for the
narrator across the whole series for consistency.

## Stage 4 — Visuals (the cost center)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_generate_video` | seconds × model rate × 20 | Each animated shot. Poll `vidiq_job_poll`. |
| `vidiq_generate_broll` | 1 | Free-ish stock fills (rain, sea, rooftops) — credit attribution required |
| `vidiq_motion_graphics` | render | Title cards, the dramatic freeze-frame text, stat/announcement buttons |
| `vidiq_job_poll` | — | Poll async video jobs; **auto-refunds on failure** |

**Cost control levers:**
- Prefer **short shots** (4s) and fewer of them; let narrator carry story.
- Use **b-roll (1 cr)** and **motion graphics** for establishing/transition beats
  instead of generating everything.
- Pick the **cheapest model that holds quality** for a given shot; reserve premium
  models (sora-2-pro, veo-3.1) for the hook shot only.
- **Never** regenerate video to fix audio/text — fix upstream.

Rough pilot estimate: ~5 shots × 4s on a mid model → **the bulk of episode cost.**
Measure exactly on the pilot before automating.

## Stage 5 — Thumbnail (medium)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_generate_thumbnail` | 22 | Generate from title + character anchor |
| `vidiq_score_thumbnail` | 5 | CTR score + feedback |
| `vidiq_refine_thumbnail` | 22 | Iterate on the best one |

Pattern: generate → score → refine once if < target. ~50 cr/episode for a strong thumb.

## Stage 6 — Assemble (cheap)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_compose` | 1 / 4s output | Stitch scenes + voiceover + music + overlays → MP4 |

A 45s episode ≈ **~12 cr** to compose.

## Stage 7 — Post-publish (analytics, ongoing)

| Tool | Cost | Use |
|---|---|---|
| `vidiq_video_stats` | 5 | Track VPH/views over time |
| `vidiq_video_comments` | 5 | Audience sentiment → feeds new STORIES ideas |
| `vidiq_channel_analytics` / `performance_trends` | 5 | Channel-level health |

---

## Ballpark cost per episode (to verify on the pilot)

| Stage | Est. credits |
|---|---|
| Titles + scoring | ~20 |
| Voiceover | ~14 |
| Video shots | **variable — the big one** |
| Thumbnail | ~50 |
| Compose | ~12 |
| **Total (ex-video)** | **~95 + video** |

→ The pilot's job is to pin down the video number so we can compute true
cost-per-episode and a credits budget per batch.

## Async pattern reminder

`generate_video` and `generate_clips` return an `mcpJobId` immediately. **Always**
poll `vidiq_job_poll` until `completed` before using the URL. Failed jobs refund.
