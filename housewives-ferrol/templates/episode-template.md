# Episode Template

Copy this into `episodes/NN-slug/episode.md` for each new episode. Designed for a
30–90s vertical Short; long-form compilations stitch several together.

---

## Metadata

- **Episode #:** NN
- **Working title:**
- **Source story:** (link to STORIES.md entry)
- **Lead characters:**
- **Logline:** (one sentence — the tiny conflict)
- **Runtime target:** ~45s
- **Status:** draft → fictionalized → scripted → voiced → composed → ✋ approved → published

## Fictionalization check (paste from STORIES.md worksheet)

- Identifying details scrubbed: ☐
- Passes the "that's so us" not "that's literally me" test: ☐

---

## Beat sheet (the escalation engine)

1. **Cold open (0–5s) — the hook.** Narrator names the absurd stakes with mock
   gravity. Strongest visual of the episode goes here (retention is won in 2s).
2. **The spark (5–15s).** The tiny inciting nothing. Establish who wants what.
3. **Escalation (15–35s).** It spirals. Each beat raises the stakes one
   ridiculous notch. Rule of three.
4. **The peak (35–45s).** Maximum absurdity / the freeze-frame.
5. **The button (45–50s).** Dry narrator moral. O Gato reaction shot. Tag for
   the next episode or a recurring runner.

## Script

> Write narrator + any character lines with timecodes. Keep it tight — every
> word is voiceover cost and attention budget. English primary; Galician/Spanish
> flavor words in *italics*, made clear by context.

```
[0:00] NARRATOR: ...
[0:05] CARME: ...
```

## Shot list (for video generation)

| Shot | Duration | Prompt (paste character anchors!) | Model | Notes |
|---|---|---|---|---|
| 1 | 4s | wide establishing, wet rooftops of Barrio das Brétemas, grey *orballo*... | sora-2 | hook |
| 2 | 4s | Carme [anchor] on balcony with binoculars... | seedance-2 | |

## Title & thumbnail

- **Title candidates:** (run `generate_titles` → `score_title`, keep best)
  1.
- **Thumbnail concept:** (face + 2–3 word text; run `generate_thumbnail` → `score_thumbnail`)
- **Tags / keywords:**

## Audio

- **Voiceover voiceId:** (from `voiceover_list_voices`)
- **Music bed:**
- **VO script char count / est. cost:**

## Production log

- Credits spent:
- Notes / what to fix next time:
