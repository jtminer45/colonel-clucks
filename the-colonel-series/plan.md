# THE COLONEL — Production Plan

A 5-episode Pixar-style animated action-drama built around the Colonel Clucks brand mascot. All-ages, dignified-absurdity tone (think Pixar's "Soul" / "The Incredibles" gravity, never slapstick). Nigeria is in a national crisis; only Colonel Clucks and the 50 old soldiers of Talon Company can expose the criminal syndicate hoarding grain and fuel behind it.

## Status at a glance

| Episode | Script | Timed script | Shot list | Video produced |
|---|---|---|---|---|
| 1 — "The File" | ✅ complete | ✅ 2:52 timed cut (`shotlist.md` + timing) | ✅ 18 shots | ⚠️ rough 7-shot draft only (rejected for quality — see Production Notes) |
| 2 — "Talon Company" | ✅ complete | — | — | — |
| 3 — "The Frost Syndicate" | ✅ complete | — | — | — |
| 4 — "The Reckoning" | ✅ complete | — | — | — |
| 5 — "Home of Generals" | ✅ complete | — | — | — |

Full scripts for all 5 episodes and the complete Character Bible live in the Claude Docs doc: **"The Colonel — Episode 1: 'The File'"** (`https://claude.ai/artifact/GeHTfoFpKEYEvX6zMCDuaw`), and are mirrored in the project as `colonel-clucks-cast-reference.md`.

## Cast (13 named characters — all have concept art)

**Hero:** Colonel Clucks
**Government:** The President, Chief of Staff, The General, The Aide
**Talon Company (The Fifty):** Sergeant Iyabo, Scout, Doc, The Professor, Flash, Anvil
**Villains (The Frost Syndicate):** Madam Frost, Bodi ("The Enforcer")

See `colonel-clucks-cast-reference.md` in the project for full descriptions. Concept art was generated across Arcads, ElevenLabs, and Renderforest as credits allowed on each.

## Production pipeline (what's actually available right now)

| Tool | What it's for | Status |
|---|---|---|
| Arcads MCP | Video generation (Seedance 2.5, native dialogue), image generation (nano-banana, etc.) | Credits exhausted (video); image generation out of credits as of last check |
| Renderforest MCP | `generate_video_story` (shot-chained continuity — the real fix for "cut and paste" flow), image generation (cheapest option, ~5 credits/image) | Very low credit balance (single digits) — needs top-up for anything beyond one image at a time |
| ElevenLabs MCP | Image/video/speech generation | 1 free image generation per day on free tier |
| Canva MCP | Image generation | Stuck on `quota_exceeded` — confirmed dead, not a connection issue |
| Higgsfield MCP | Image/video generation | Free tier cannot spend credits on any generation — hard blocked without a paid plan |
| Google Flow / Veo | Free, user's own account, no credit constraints from this side | **Primary free route** — shot list below is written for it |

## Recommended path forward

1. **Episode 1**: use `shotlist.md` in this folder with Google Flow/Veo (free), chaining each shot's last frame into the next for continuity — this is the fix for the "feels like cut and paste" problem from the first Arcads draft.
2. Once a tool has real budget again (Renderforest top-up, or Arcads credits renew), re-run Episode 1 through `generate_video_story` for a single continuous native render instead of manually chaining.
3. Repeat the shot-list + timed-script process for Episodes 2–5 once Episode 1's pipeline is validated.

## Key decisions / constraints to remember

- Tone: serious, dignified, Pixar-hero level — never goofy. No gore, no real violence; action is "Pixar set piece" (consequence-light, kinetic, no blood).
- Every human character is Black Nigerian, styled with real regional specificity (agbada, Nigerian Army dress uniform, Abuja corporate suits) — never generic-African.
- Colonel Clucks' arc is driven by "The Wound" — Talon Company's last stand at the Egbe Crossing, 11 years before Episode 1 — not just competence-porn.
- Visual style locked: Pixar/Disney-quality 3D, warm textured lighting, Army Green (#4A5D23) / Gold (#E8A317) / Cream (#FFF6E0) / Charcoal (#232A14) palette discipline.
