# PW-3: Splashy (plan, 2026-12-07; S1 to S3 built 2026-12-08)

Roadmap: Pooltoys track, "PW: a second water sim". The switch **Water: Now / Splashy / Real**. Splashy is today's water
(tilting surface with waves) plus drops that are thrown off it and fall back in. It is the cheap middle setting, and
what PW-4's Real falls back to when it has scaled itself down to nothing.

## What we know going in

- The phone has room: after PW-2 the iPhone 15 runs 20,000 FLIP particles at 60 fps for minutes. Splashy needs a few
  hundred drops, so its cost should be too small to see (goal: under 0.3 ms a frame, no change in the 1-minute test).
- The pieces exist already:
  - his inside picture (`pwInside` / `pwSd`, "how far inside the skin", made cheap by PW-2), for drops hitting walls;
  - the wave grid (`WV`, `waveBump`) on the body's surface, for where drops leave and where they land;
  - each container's surface (`CO[i]`: normal `n`, level `c`), for "is this drop back in the water?";
  - PF-3a's outside drops and puddles (`LK.drops`, `puddle`), for splashes outside him.
- P2-i (landing splash, "a pebble in a pond", free fall in the air) was planned but never built. Its drops are this step;
  its pebble rings and free fall are folded in here as S2, so there is one splash plan, not two.
- `PW` / `pw...` is LAB ONLY. Splashy must be **in the pooltoy block** so Mixmo gets it through `pt_sync.py`. So Splashy
  is its own small code (`SP` / `sp...`), not a slice of the particle test, and it uses only what the block has.

## Steps

### S1: drops thrown from the surface (small to medium)

- **Where drops come from:** the surface itself. Wherever the wave grid's water moves up fast (faster than a set speed),
  drops leave from that spot with its speed plus a little spread. So hard landings, Drop, a flip landing, shaking him
  and slamming into a stop all splash by themselves, and gentle walking doesn't. No list of moves to keep up.
  Limbs have no wave grid: they throw drops when their surface jolts (the same rule on the surface's swing speed).
- **Flight:** each drop falls with the gravity the water feels (his own frame, as the particles do), so in a flip they
  fly the right way.
- **Walls:** `pwSd` says when a drop reaches the skin; it bounces off softly (most of its speed lost), so drops run down
  the inside of the vinyl rather than ping about.
- **Back in:** below its container's surface, a drop is taken back and gives a small `waveBump` where it went in, so
  the rain of drops ripples the surface.
- **Count:** at most 400 alive (setting), oldest go first. Drops live in his own frame, so they move with him.
- **The water amount:** drops are drawn only and don't count as water (as P2-i said). 400 drops of 0.5 cm are about a
  quarter of a litre out of 109; the level doesn't need to dip. `lab.py`'s "water constant" checks stay as they are.
- Splashy needs `pwInside` without the particle test, so that part of PW moves into the block (it is plain maths, no
  drawing), with the slice-a-frame build from PW-2.

### S2: the pebble and free fall (from P2-i; medium)

- **Free fall:** in the air the surface loosens and drifts with the motion it had at take-off, instead of freezing.
- **The pebble:** on landing, a sharp push at the middle of the body's surface, sized by how fast he came down. A column
  jumps up (which throws drops by S1's rule) and rings run outwards, hit the walls and come back. Today's landing (rings
  in from the walls) stays in Now, so the switch compares old and new.
- A higher wave limit in Splashy, so the splash can climb the walls.
- **Splash strength** slider (P2-i's "adjustable").

### S3: drawing (small)

- The drops are one instanced draw of small balls, in the water's colour and shine, drawn after the water and before
  the near wall, so the see-through skin tints them like the rest of the water. Moving drops are stretched along their
  speed a little (a streak), so a few hundred read as spray.
- Floats, the tube toy and the Capsule first. GLB models later (their drawer is different; P3).

### S4: splashing outside (small to medium)

- **Landing in a puddle:** when he lands where a puddle is (PF-3a), the puddle throws drops outwards (PF-3a's outside
  drops), sized by the landing and the puddle; they fall back into puddles. The puddle loses nothing overall.
- **The pond:** waits for PF-2. Then landing on the water makes a crown and drops outside, and PW-5's ripples.

### S5: the switch, Mixmo, tests, iPhone (small)

- **Water: Now / Splashy** in the panel (Real stays in the particle test until PW-4), remembered.
- `pt_sync.py`, then Splashy in Mixmo's Pooltoy panel; `pt_sync.py --check`.
- New kept test `tests/pooltoy/splashy.py`: a hop throws few drops, a big Drop many; no drop ends up outside his skin;
  all drops back in within a few seconds of stillness; Now gives exactly today's picture and levels (`lab.py --against`);
  the count limit holds; the same in Mixmo (`pt_mixmo.py`).
- iPhone: the 1-minute test with Splashy on (it shows as a line in its report), and by eye: Test run, Drop, flip.

Done when: Hop, Jump and Drop give clearly different splashes; shaking him splashes; drops run down the walls and
ripple the surface; Now is unchanged; same frame rate as Now on the iPhone; it works the same in Mixmo.

## Decided (user, 2026-12-08)

1. Drops slide down the inside of the vinyl (soft, most of their speed lost). 2. Default amount: a few on a hop, lots
on a Drop. 3. Drawn only, not taken out of the level. 4. The pebble and the drawing first (S1 to S3), then S4 and S5.

## Built (2026-12-08): S1 to S3, and the switch

- **Water: Now / Splashy** and **Splash strength** (0 to 2) in the Water section, remembered (`S.wsim`, `S.splash`).
  Now is the default and unchanged (`lab.py`: 0 failures).
- His own frame and inside picture (`PW`, `pwFrame`, `pwInside`, `pwSd`, from the particle test) moved into the block;
  the picture also records each cell's container (`PW.sid`, from `BALLM`, filled in `ballsFrom`).
- `SP` / `SPC` / `sp...` (before the Test run code): `spStep` (end of `levels`), `spPebble`, `spEmit`, `spDraw` (in
  `draw`). Drops leave cells whose column went up faster than 120 cm/s since the last frame (`WV.ex`, recorded before the
  wave height limit stops it: that is what sprays). The pebble also throws a crown: about 200 x ((landing speed - 150) /
  500)^2 drops round the middle (all round the ring on a float, which has no water in the middle).
- In Splashy the landing's rings in from the walls are at 35%, waves in the air die out slowly instead of fast, and the
  middle domes up a little while weightless (`SPC.DOME`).
- Drawing: one `InstancedMesh` of small balls at render order 16 (after the water, before the near wall), stretched up to
  3x along their speed.
- Test browser counts (made per move): toy jump 132, Drop 241, flips about 46; unicorn jump 155, Drop 683 (up to 400 alive),
  flips about 300; Capsule jump 152, Drop 248; walking and running 0 on all three.
- Kept test `tests/pooltoy/splashy.py` (as above, plus drops inside the skin and all back once he is still).
- Mixmo has it through `pt_sync.py` (floats.py, leaks.py: 0 failures; pt_mixmo.py: its one failure, "2D renderer", was
  there before this change). Not looked at in Mixmo by eye yet.
- Not yet: limbs throw no drops (no wave grid; only the body splashes); the iPhone check; S4 (puddle); a readout line.

## Questions for you (answered above)

1. Drops that run down the inside of the vinyl (soft bounce, as above), or drops that bounce off the walls?
2. How much splash by default: a few drops on a hop, lots on a Drop (my guess), or always lively?
3. Should drops be water that's taken out of the level while they fly (exact, but the level flickers on big splashes),
   or drawn only (as planned)?
4. Order: S1 to S3 first and judge by eye, then S4 and S5? Or the switch and Mixmo early, so you can try it in Mixmo?
