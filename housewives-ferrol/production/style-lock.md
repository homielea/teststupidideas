# Style Lock — the one sheet to rule them all

The **operational** reference every generation step reads first. If the bible is
the *why*, this is the *what-you-paste*. When look/sound/cast are ambiguous, this
sheet wins. Keep it short enough to actually re-read every time.

> Source-of-truth split: **tone/world** → `series-bible.md` · **full cast +
> anchors** → `characters.md` · **operational lock (this file)** → the checklist
> you run before hitting generate.

---

## 🎨 The look (locked)

| Dimension | Locked value |
|---|---|
| **Style** | Stylized **2.5D storybook-motion** animation. Warm but overcast. Never photoreal, never flat-cartoon. |
| **Palette** | Slate greys · granite · mossy green · fog white — with **pops of laundry-line color** (each character's signature hue) |
| **Aspect** | **9:16 vertical** for Shorts (primary) · 16:9 masters for compilations |
| **Signature shots** | (1) slow dramatic **push-in on a face mid-realization** · (2) **wide wet-rooftops** establishing · (3) **over-the-shoulder gossip** framing |
| **Weather** | *Orballo* (drizzle) in almost every exterior. Rain is a character. |
| **Consistency method** | Paste the character **anchor verbatim** (never describe fresh) · lock one **reference frame** per character in `episodes/_assets/refs/` · lean on narrator + situation over long continuous character shots (gen drifts) |

## 🔊 The sound (locked)

| Dimension | Locked value |
|---|---|
| **Narrator** | Dry, theatrical — *Attenborough-meets-telenovela*. The star. English, comfortable Galician pronunciation. **One locked `voiceId`, reused every episode.** |
| **Music** | Light comedic underscore · **mock-epic strings** swelling over non-events · a **gaita sting** on the punchline |
| **SFX** | Rain bed under everything · café murmur · the **WhatsApp *ping* of doom** |

## 🎬 The format (locked)

- **Runtime:** 30–90s vertical Short (target ~45–70s).
- **Structure:** cold-open hook → the tiny spark → escalation (**rule of three**)
  → the absurd peak/freeze → dry narrator button + **O Gato reaction**.
- **The narrator's job:** treat a parking dispute like the fall of Rome. Opens
  cold with mock gravity, closes with a dry moral.
- **North star:** *"Small place. Small problems. Enormous feelings."*

---

## 👥 Cast at a glance

Full personalities + exact prompt anchors live in
[`characters.md`](../characters.md) — **always paste from there.** This is the
recognition key.

### The Five (recurring core)
| Name | Role | Signature color | Prop |
|---|---|---|---|
| **Carme** | the General (WhatsApp ruler, balcony surveillance) | burgundy cardigan | clipboard |
| **Manola** | the Rival (drama is oxygen) | leopard-print | huge sunglasses |
| **Sari** | the Innocent (audience POV, detonates feuds by being nice) | soft yellow raincoat | full shopping bag |
| **Dona Pilar** | the Oracle (three words end any war) | all black + jade brooch | cane she doesn't need |
| **Rosa** | the Wildcard (divorced, past caring, secretly wisest) | electric teal tracksuit | can of *Estrella* |

### Recurring guest
| Name | Role | Signature color | Prop |
|---|---|---|---|
| **Ingrid** | the Auditor (beloved-strict expat; cares more than the natives) | olive + hi-vis | spirit level |

### Supporting / motifs
- **Suso** — Café Central's weary neutral-ground patron saint (dish towel).
- **The Narrator** — unseen co-conspirator (voiceover only).
- **O Gato** — fat ginger cat; silent judge; the end-button of every episode.

### Episode guests (anchor per-episode)
- **Mavi** (Ep.01, hairdresser) · **Estíbaliz** (Ep.01, *tanatoestética*) ·
  **Xurxo** (Ep.01, the ex) · **Lito** (Ep.02, the "garden" grower).

---

## ✅ Pre-generation checklist (run every time)

1. **Aspect 9:16?** Vertical unless it's a compilation master.
2. **Anchor pasted verbatim** for every character on screen? (No fresh descriptions.)
3. **Reference frame** attached where the model supports it (`ingredients`)?
4. ***Orballo* / wet look** in exteriors? Warm-overcast palette?
5. **One locked narrator voice** — same `voiceId` as prior episodes?
6. **Signature framing** used for the emotional beat (push-in on the face)?
7. **O Gato button** on the ending?

## 🚫 The two non-negotiables (never automate past these)

1. **Agents produce, the human publishes.** The loop runs to the rendered MP4,
   then **stops** for approval. Never auto-upload.
2. **Fictionalize everything.** No real Ferrol person/place/business 1:1.
   Composite names, invented characters, fictional Barrio das Brétemas. When in
   doubt, the human gate decides.
