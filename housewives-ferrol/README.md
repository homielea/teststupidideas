# The Desperate Housewives of Ferrol

An AI-produced satirical animated comedy series about life in a fictional
Galician *barrio* — inspired by the real, absurd, beautiful chaos of small-town
life in Ferrol, Galicia. Produced by an agent pipeline, curated by a human,
published to YouTube.

> **Working title:** *The Desperate Housewives of Ferrol*
> **Format:** Short-form (Shorts/Reels, 30–90s) + long-form compilations (8–12 min)
> **Language:** English (primary) — Galician/Spanish flavor in names, places, expressions
> **Status:** 🟡 Pre-production / scaffolding

---

## The premise

Five women, one drizzly *barrio* by the *ría*, and an endless supply of feuds,
schemes, funerals-that-turn-into-parties, and gossip that travels faster than
the 4G. It's *Desperate Housewives* crossed with *Aquí no hay quien viva*,
soaked in *orballo* and served with *pulpo*. Every episode dramatizes one small,
universally-relatable human absurdity — fictionalized from real life.

See [`series-bible.md`](./series-bible.md) for tone & world, and
[`characters.md`](./characters.md) for the cast.

---

## The two rules that keep this monetizable

YouTube's 2025 Partner Program update demonetizes **"mass-produced and
repetitive"** content. A faceless AI channel on an automation loop is exactly
the profile reviewers scrutinize. Two non-negotiable rules keep us on the
right side of it:

### Rule 1 — The loop *produces*, the human *publishes*
Agents draft the entire episode. **Nothing uploads without human approval.**
That curation gate is what makes the channel "original and authentic" rather
than "mass-produced." It is also our quality bar. See
[`production/loop-spec.md`](./production/loop-spec.md).

### Rule 2 — Fictionalize, always
Ferrol has ~64,000 people. A recognizable real neighbor = real defamation /
privacy exposure under Spanish law. Every character is a **composite**, every
name **invented**, the *barrio* itself **fictional** (Barrio das Brétemas).
Real life is *fuel*, never *photocopy*. See [`STORIES.md`](./STORIES.md) for how
raw material gets laundered into fiction.

---

## Repository layout

```
housewives-ferrol/
├── README.md              ← you are here
├── series-bible.md        ← tone, world, visual & audio style, the barrio
├── characters.md          ← the recurring cast (composite, fictional)
├── STORIES.md             ← raw real-life material → fictionalization worksheet
├── templates/
│   └── episode-template.md   ← the structure every episode follows
├── production/
│   ├── loop-spec.md          ← the agent production loop + approval gate
│   └── pipeline.md           ← stage-by-stage tool map with credit costs
└── episodes/                 ← one folder per episode (scripts, assets, metadata)
```

## The production pipeline (high level)

```
 raw story  →  fictionalize  →  script  →  title+SEO  →  voiceover
   (you)        (agent)        (agent)     (agent)       (agent)
                                                            │
        publish  ←  ✋ HUMAN GATE  ←  compose  ←  thumbnail ←┘
        (you)                        (agent)     (agent)
```

Full tool mapping and per-stage credit costs in
[`production/pipeline.md`](./production/pipeline.md).

## Roadmap

- [x] Scaffold repo, series bible, cast, pipeline spec
- [ ] Validate niche (competitor + keyword research)
- [ ] Lock channel name & positioning
- [ ] Produce pilot episode end-to-end (measure real credit cost)
- [ ] Wrap pipeline into the agent loop with approval gate
- [ ] Launch + first 10 episodes
