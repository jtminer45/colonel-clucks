# THE COLONEL — Episode 1: "The File"
## Google Flow / Veo shot-chained production script (free route, zero credits spent)

### WHY THIS VERSION IS DIFFERENT
Last time, each shot was generated independently with no visual link to the one before it — that's why it felt like "cut and paste." This version fixes that two ways:
1. **Locked description blocks** (style + each character) are pasted into every single prompt, word-for-word, so the model never reinvents how someone looks.
2. **Frame-chaining**: in Google Flow, after each shot finishes, grab its LAST FRAME (download it, or use Flow's "use as image" button) and feed it in as the starting image for the NEXT shot via image-to-video mode. This is the single biggest fix — it forces continuity of lighting, position, and character model between cuts, instead of every shot being a blind re-roll.

If your Flow/Veo tier doesn't support image-to-video continuation, the fallback is: generate each shot, then in the prompt for the next one, describe the end of the previous shot's action as the FIRST beat of the new prompt (overlap by half a second) so an editor can cut on action instead of a hard cut. I've written both into the chaining notes below.

---

### LOCKED STYLE BLOCK — paste at the start of every single prompt, unchanged
```
Pixar/Disney-quality 3D animated feature film still, warm textured cinematic lighting,
believable physical materials (real feather texture, dust, worn fabric, rain-slicked
surfaces), shallow depth of field, filmic color grade. NOT flat cartoon or vector style —
full CG feature-film render quality. Color palette dominated by Army Green (#4A5D23),
Gold (#E8A317), Cream (#FFF6E0), Charcoal (#232A14). Serious, dignified tone — a grounded
military-thriller mood, not slapstick. No gore, no real injury, all-ages appropriate.
```

### LOCKED CHARACTER BLOCKS — paste the relevant one(s) into any shot featuring that character

**COLONEL CLUCKS:**
```
Colonel Clucks: a proud, broad-shouldered anthropomorphic rooster built like a seasoned
army officer — weight and presence in his stance, never scrawny or cartoonish. Cream
plumage deepening to warm charcoal at the tail feathers. Wears a scuffed, sun-faded Army
Green helmet with a gold star, worn naturally like real gear, not a costume. One long tail
feather stands stiffer than the rest, like an earned ribbon. Calm, steady expression,
slight downward gaze — dignity, never menace, never goofy. Moves unhurried and deliberate,
even under pressure.
```

**THE PRESIDENT:**
```
The President: a dignified late-middle-aged Black Nigerian man, tired eyes, carries the
weight of the nation visibly. Wears a tailored dark suit in formal government settings
(or a deep indigo/forest agbada for ceremonial moments). Fictionalized, not based on any
real individual.
```

**CHIEF OF STAFF:**
```
Chief of Staff: a Black Nigerian man in a sharp, modern tailored suit, anxious but
controlled bearing, Abuja corporate polish.
```

**THE GENERAL:**
```
The General: a Black Nigerian man in Nigerian Army dress uniform with rank insignia and
beret, sharp and authoritative, visibly skeptical.
```

**THE AIDE:**
```
The Aide: a young, earnest Black Nigerian man, junior staffer, simple slightly ill-fitting
suit, nervous but certain energy — the only one in the room who believes the file.
```

---

### CONTINUITY CHAIN MAP (shoot in this order)
Scene 1 (Prologue, 4 shots) → Scene 2 (War Room, 3 shots) → Scene 3 (Briefing, 3 shots) → Scene 4 (Montage, 4 shots) → Scene 5 (The Gate, 4 shots) = **18 shots total, ~8s each ≈ 2.4 min finished cut.**

---

## SCENE 1 — PROLOGUE: "THE BROADCAST"

**Shot 1** (new generation, no chain — this opens the film)
> [LOCKED STYLE BLOCK] + A dark room resolving from black static into a wall of mismatched screens — a market stall's cracked TV, a phone propped on a dashboard, a flatscreen in a crowded room — all tuned to different news stations. Camera slowly pushes in across the wall of screens. On the nearest screen, a grave news anchor (NNN ANCHOR) speaks direct to camera.
> **Dialogue (lip-synced, NNN Anchor):** "For the third week running, supply convoys have failed to reach major markets across the country—"
> Duration: 8s.

**Shot 2** (chain: start frame = last frame of Shot 1, OR open on action-overlap: "the same wall of screens, now favoring a second screen")
> [LOCKED STYLE BLOCK] + Continuing from the same wall of television screens, camera whip-pans to a second screen: a different anchor (PLATEAU LIVE ANCHOR), same urgent tension, same lighting setup as Shot 1 for visual consistency.
> **Dialogue:** "—shelves across the region remain empty, as the Federal Government faces growing pressure to act—"
> Duration: 6s.

**Shot 3** (chain from Shot 2's last frame)
> [LOCKED STYLE BLOCK] + Camera cuts to a third screen on the same wall: a phone-in caller's voice on a radio display, waveform visualization, voice shaking with frustration not fear.
> **Dialogue (Caller, V.O., no lip sync needed — radio only):** "We just want to know somebody, anybody, is doing something!"
> Then a fourth screen: a street reporter standing in a restless crowd, microphone raised.
> **Dialogue (Street Reporter):** "Tonight, many are asking the same question the Presidency itself is reportedly asking behind closed doors—"
> Duration: 8s.

**Shot 4** (chain from Shot 3's last frame)
> [LOCKED STYLE BLOCK] + All the screens on the wall cut to black at once, in perfect unison, like a held breath. Hold on pure darkness for a beat. Total silence.
> No dialogue.
> Duration: 3s.

---

## SCENE 2 — "WAR ROOM"

**Shot 5** (new generation — location change, but open on "silence, then—" to bridge from Shot 4)
> [LOCKED STYLE BLOCK] + [CHIEF OF STAFF block] + [THE GENERAL block] + [THE AIDE block] + Interior, Presidential Villa war room, Abuja, night, rain hammering tall windows. Wide shot: generals arguing over a map covered in red pins, aides juggling ringing phones, screens flickering with scenes of stalled convoys. At the head of a long table, THE PRESIDENT sits very still — the only still thing in the frame.
> **Dialogue (Chief of Staff):** "Mr. President, the military option isn't viable. Not in time."
> Duration: 8s.

**Shot 6** (chain from Shot 5's last frame — same room, continue blocking)
> [LOCKED STYLE BLOCK] + [THE AIDE block] + Same war room, same lighting and rain. A young AIDE hesitates at the door, then steps forward and slides a single folder stamped "CONFIDENTIAL" in heavy red ink onto the table. Every eye in the room follows it.
> **Dialogue (General, scoffing, not opening it):** "What is this."
> **Dialogue (Aide, quiet, certain):** "Sir — it's the only name left on the list."
> Duration: 8s.

**Shot 7** (chain from Shot 6's last frame)
> [LOCKED STYLE BLOCK] + [LOCKED PRESIDENT block] + Same war room. Close-up: The President's hand reaches out, slow, and opens the folder.
> No dialogue — hold on his face as he looks down. Rain still audible on the windows behind him.
> Duration: 5s.

---

## SCENE 3 — "THE BRIEFING"

**Shot 8** (chain from Shot 7's last frame — direct continuation)
> [LOCKED STYLE BLOCK] + [LOCKED PRESIDENT block] + Extreme close-up on the open folder in The President's hands: a single photograph, almost entirely in shadow — just a silhouette, no features. Beneath it, where a name should be, only "??" is printed. One line at the bottom: "ORIGIN: LANGTANG, PLATEAU STATE — HOME OF GENERALS."
> **Dialogue (President):** "Is this the only option?"
> No one answers. Hold on silence.
> Duration: 8s.

**Shot 9** (chain from Shot 8's last frame)
> [LOCKED STYLE BLOCK] + [LOCKED PRESIDENT block] + Same close framing, The President turns a page: another photo, the same silhouette further away, almost swallowed by mist and farmland.
> **Dialogue (President, quieter):** "Is this all we have?"
> Duration: 6s.

**Shot 10** (chain from Shot 9's last frame)
> [LOCKED STYLE BLOCK] + [LOCKED PRESIDENT block] + The President closes the folder slowly, sets his hand flat on top of it like he's holding something down.
> **Dialogue (President, barely audible):** "...Will he come to our aid?"
> Duration: 6s.

---

## SCENE 4 — "THE MONTAGE" (no dialogue, pure visual — score-driven)

**Shot 11** (new generation — hard location change, dawn in the highlands)
> [LOCKED STYLE BLOCK] + Exterior, misty green highlands at dawn, Langtang, Plateau State. Wide shot: a silhouette moves through the mist at a steady, disciplined run — unhurried, the kind of pace kept every morning for years. We never see the face, only the shape, feathers catching the early light at its edges. Score: low, serious, more war film than comedy.
> Duration: 8s.

**Shot 12** (chain from Shot 11's last frame)
> [LOCKED STYLE BLOCK] + Continuing the montage: the same silhouette hauls a sack of feed across a farmyard before sunrise, alone, no one watching. Cut to weighted drills — dumbbells rigged to a makeshift frame — repeated in total silence, same color grade and lighting as the previous shot.
> Duration: 8s.

**Shot 13** (chain from Shot 12's last frame)
> [LOCKED STYLE BLOCK] + Close-up: a wing sorts through a row of tools with total precision, each one returned to its exact place. Same hands/silhouette design as previous shots — cream feathers, no face shown.
> Duration: 6s.

**Shot 14** (chain from Shot 13's last frame)
> [LOCKED STYLE BLOCK] + Final montage beat: wide shot, the silhouette standing at the top of a ridge at sunrise, back to camera, a comb/crest catching the light, facing out over hills and farmland stretching to the horizon. Score builds, then cuts out hard on the last frame.
> Duration: 8s.

---

## SCENE 5 — "THE GATE"

**Shot 15** (new generation — location/tone change, but can describe "the score cutting out" from Shot 14 as the opening beat)
> [LOCKED STYLE BLOCK] + [CHIEF OF STAFF block] + Exterior, dirt road, farm gate, Langtang, continuous day. A convoy of black SUVs tears up the road, dust rising in a wall behind them. They skid to a stop at a modest farm gate with a hand-painted sign swinging in the wind. Doors fly open, armed escorts emerge. The Chief of Staff steps out first, straightening his jacket, visibly out of his element.
> Duration: 8s.

**Shot 16** (chain from Shot 15's last frame)
> [LOCKED STYLE BLOCK] + [CHIEF OF STAFF block] + [THE AIDE block] + Same gate, continuous. Beyond the gate: smoke curling from a cookfire, the quiet sounds of a working farm, utterly unbothered by the small army that just arrived.
> **Dialogue (Chief of Staff, to the Aide, low):** "This is the address?"
> **Dialogue (Aide):** "This is the address."
> Duration: 6s.

**Shot 17** (chain from Shot 16's last frame)
> [LOCKED STYLE BLOCK] + The gate creaks open on its own. Silence except the wind. A shape steps into frame from the shadow of the gatepost — seen only from behind, unhurried, exactly as composed as the montage promised.
> **Dialogue (Chief of Staff, steadying his voice):** "We're looking for—"
> Duration: 6s.

**Shot 18** (chain from Shot 17's last frame — THE REVEAL)
> [LOCKED STYLE BLOCK] + [LOCKED COLONEL CLUCKS block] + Same gate, same framing. The shape turns to face camera — the full reveal of Colonel Clucks for the first time: calm, steady gaze, helmet catching the daylight, one long tail feather. Hold on his face for a beat. Then hard cut to black.
> Duration: 6s.
> **(End card / title card over black: "END OF EPISODE ONE." — add in post or via Flow's text-on-screen option.)**

---

### POST-PRODUCTION (free, no extra credits)
1. Download all 18 clips from Flow in order.
2. Concatenate with ffmpeg (I can do this for you once you've downloaded them — send them back to me and I'll stitch + add simple crossfades at the 5 scene breaks only, hard cuts within scenes).
3. Add the news-broadcast SFX (TV static, rain, phone rings) and score — Flow/Veo often renders ambient sound natively; if not, there are free stock SFX libraries (freesound.org) for rain/static/phone-ring, and you can generate a simple orchestral score bed with Suno's free tier.

### IF YOU WANT TO SPEND THE REMAINING 125 ARCADS CREDITS
Save them. 125 credits is not enough to redo a full 15–18 shot episode, but it IS enough for one or two "hero" shots. My recommendation once this Flow version exists: use the 125 credits only if a specific shot from Flow comes out visually weak and needs a one-off high-quality replacement (e.g. Shot 18, the reveal) — don't spend them on a wholesale redo.
