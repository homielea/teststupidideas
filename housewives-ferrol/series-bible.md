# Series Bible — *The Desperate Housewives of Ferrol*

The single source of truth for tone, world, and style. Every agent in the
production loop reads this before writing or generating anything. If output
doesn't match this bible, it doesn't ship.

---

## 1. Logline

In **Barrio das Brétemas** — a fog-soaked neighborhood above the *ría* — five
women wage daily war over gossip, grudges, casseroles, and the last word.
Nothing big ever happens. Everything is the end of the world.

## 2. Tone

- **Warm satire, never cruel.** We laugh *with* the *barrio*, not down at it.
  The women are ridiculous and entirely lovable.
- **The stakes are tiny; the drama is operatic.** A misplaced *empanada*, a
  parking spot, a wrongly-RSVP'd communion — treated like Greek tragedy.
- **Telenovela grammar, sitcom heart.** Dramatic zooms, record-scratch freezes,
  voice-of-God narrator who has *opinions*.
- **Galician fatalism as comedy.** Rain is a character. "*Habelas, hainas*"
  (about the *meigas* — witches) is the worldview: nobody believes, everyone
  is careful just in case.

**Comparable shows (for the algorithm and for vibe):** *Desperate Housewives*,
*Aquí no hay quien viva*, *Fawlty Towers*, *Schitt's Creek*, *Gavin & Stacey*.

## 3. The world — Barrio das Brétemas

A **fictional** neighborhood inspired by Ferrol & the Rías Altas. Grid streets
that flood, a *praza* with one café everyone fights over, a constant smell of
the sea and someone's *caldo*. Landmarks:

- **Café Central** — the neutral-ground battleground. Run by long-suffering Suso.
- **The communal stairwell** — where feuds are conducted by passive-aggressive note.
- **The *ría*** — beautiful, indifferent, always grey.
- **The *mercado*** — intelligence-gathering HQ. Whoever controls the fishmonger
  queue controls the *barrio*.

**Running motifs:** never-ending *orballo* (drizzle), the gaita heard from
nowhere, funerals that become parties, *Estrella* at 11am, the meiga nobody
admits to consulting, the WhatsApp group "Veciñas das Brétemas (oficial)" and
its breakaway rival group.

## 4. Recurring structure

Every episode is one tiny conflict, escalated absurdly, resolved with a wink.
See [`templates/episode-template.md`](./templates/episode-template.md). The
narrator opens cold, names the stakes with mock gravity, and closes with a dry
moral. Galician/Spanish words are sprinkled in and made clear by context — they
are flavor, not a barrier.

## 5. Visual style

- **Look:** stylized 2.5D animation / storybook-motion. Warm but overcast
  palette — slate greys, mossy greens, granite, pops of laundry-line color.
- **Aspect:** vertical **9:16** for Shorts (primary), 16:9 masters for compilations.
- **Recurring framing:** the dramatic slow push-in on a face mid-realization;
  the wide establishing shot of wet rooftops; the over-the-shoulder gossip shot.
- **Consistency anchors:** each character has a fixed silhouette, color, and prop
  (see characters.md) so they're recognizable across episodes despite gen variance.

> **Production note:** AI video gen drifts on character identity between clips.
> We hold consistency through (a) fixed wardrobe/color descriptors copied verbatim
> into every prompt, (b) reference images / `ingredients`, and (c) leaning on
> narrator + situation rather than long continuous character shots.

## 6. Audio style

- **Narrator:** dry, theatrical, David-Attenborough-meets-telenovela. The star of
  the show. English with comfortable Galician place/name pronunciation.
- **Music:** light comedic underscore; a gaita sting for punchlines; dramatic
  string swells for non-events.
- **SFX:** rain bed under almost everything. Café murmur. The WhatsApp *ping* of doom.

## 7. Hard guardrails

- ✅ Composite, fictional characters only. Invented names. Fictional *barrio*.
- ✅ Punch sideways and up, never down. No real named individuals.
- 🚫 No real Ferrol residents, businesses, or identifiable events 1:1.
- 🚫 No politics/religion as targets (Ferrol's history is sensitive) — keep it domestic.
- 🚫 Nothing that reads as harassment of a real person if they saw it.

## 8. The one-line North Star

> *"Small place. Small problems. Enormous feelings."*
