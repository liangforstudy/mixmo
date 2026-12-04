# Handoff: Giraffe Baller character → Mixmo (main app)

From: the session that built the giraffe demo (2026-11-14)
To: the agent working on Mixmo.html

## What was built

A standalone, single-file three.js demo of a new character: a **realistic giraffe that walks on its hind legs like a basketball player**, wearing removable PE/basketball clothes (mesh tank-top jersey + shorts). It was built to the user's "portable procedural character" spec so it can be dropped into Mixmo with little glue.

- Source file: `giraffe-baller.html`. The published artifact below is always the newest copy. The Project copy `claude/giraffe-baller.html` predates the coat profiles, so read the artifact (read_artifact) for the latest code.
- Published artifact (owner-only): https://claude.ai/artifact/UvKFcKrktSGWq9RxnVSdEZ
- Mixmo itself was **not** touched.

## Structure (the porting contract)

The file is split into three parts. Only part 3 uses three.js.

1. **CHARACTER DATA**: plain JSON-friendly objects: `CHARACTER.shape`, `CHARACTER.limbs`, `CHARACTER.animations`, `CHARACTER.modes`.
2. **POSE**: `pose(params, phase) -> skeleton`. Pure: no clock, no randomness, no state. Bones are turned (FK + fixed-length 2-bone IK), never averaged.
3. **DRAW**: `draw(skeleton, ballPos, R, opts)`, built only from `R.tube(a, b, rA, rB, colorKey)` and `R.ball(c, r, colorKey)`.

Everything between the `// (1) CHARACTER DATA` and `// (3) DRAW` comments can be copied as-is. It has no DOM or three.js dependencies (the headless test imports exactly that slice).

### Coordinates / scale
Y up, faces +Z, +X = character's LEFT, ground y=0. Standing height ≈158 with the default neck, hips at 78. The character stays at the origin. The host moves it by `travel` (units/s). Stance-foot sweep is derived as `travel * duty / speed`, so planted hooves stay still against the ground at any blend.

### Skeleton returned (exactly the spec shape)
```
{ body:{o, up, fw},                      // up/fw are POINTS (o + unit dir)
  legs:{ phBL:{hip, pts:[knee, hock, paw, toe]}, phBR:{...} },
  arms:{ "1":{sh, el, ha}, "-1":{sh, el, ha} },   // 1 = left (+X)
  head:{ base, top, o, up, fw },          // neck base/top + head frame (points)
  tail:[p0..p6] }
```
Leg points map to giraffe anatomy: knee = stifle (bends forward), hock (bends back), paw = fetlock, toe = hoof tip. Arms are the front legs: `el` = carpus ("knee"), `ha` = hoof base. DRAW adds a 4.5-unit hoof beyond `ha` along the forearm.

## Animations (9, all looping)

| key | label | notes |
|---|---|---|
| idle | Idle | weight shift, breathing, looks around, tail swish (speed 0.25 → 4 s loop) |
| walk | Walk | giraffe neck-bob (2×/cycle), counter arm swing, travel 44 |
| run | Run | flight phase (duty 0.38), neck forward, travel 180 |
| dribble | Dribble (stand) | right hoof dribbles 2×/cycle, left arm guards |
| dribbleRun | Dribble drive | one bounce per step, travel 115 |
| jumpShot | Jump shot | crouch→jump→push-shot from chest (neck tilts aside, since a giraffe's neck blocks an overhead shot)→land; ball goes up and is caught at phase 1, so the loop is seamless |
| defense | Defense stance | wide crouch, arms out, big lateral weight shifts |
| jumpingJacks | Jumping jacks (PE) | 2 hops/cycle, arms to overhead, neck bobs |
| warmUp | Warm-up | neck circles + arm circles |

All animations share the **same 37 numeric keys**, built from a `BASE` object via `anim({...overrides})`. At runtime they're full flat objects. Notable keys beyond the spec's required ones:
- gait: `duty`, `lift`, `stanceW`, `footZ`, `crouch`, `bob`, `shift`, `lean`, `sway`, `twist`, `breathe`
- arms: `armRaise` (pitch), `armSpread` (frontal), `armIn` (toward midline), `elbowBend`, `armSwing`, `armCircle`
- neck/head: `neckLean`, `neckSway`, `neckTilt` (constant side offset), `neckBob`, `neckCircle`, `headPitch` (world-relative, + = nose down), `headTurn`
- tail: `tailSwing`, `tailLift`
- events: `hop` (2 per cycle), `jump` (jump-shot timeline height), `jacks`, `shoot` (weight of the shot arm timeline `SHOT_KF`), `dribble` (weight of the right-hand dribble), `dribbleRate` (**kept at 2 in every animation** so blends never produce off-beat bounces), `ballOn` (>0.5 shows ball)

Blending: `blendParams(a, b, k)` lerps every number; keys starting with `ph` go the short way round. The demo blends over 0.6 s with smoothstep.

## Extras beyond the spec (to decide how to host in Mixmo)

1. **Basketball prop:** `ballPose(params, phase, skeleton) -> [x,y,z] | null`, a separate pure function, so `pose()` keeps the exact spec shape. For the jump shot it calls `pose()` at the release phase (0.47) and at phase 0 to build the flight arc. Ball radius is `CHARACTER.shape.ballR` (5).
2. **Neck-length slider (user request):** writes `CHARACTER.shape.neck`, range 18 (cartoon) to 100 (real-giraffe ratio, neck ≈ hind-leg length). Default 44 fits the 156/78 frame. Neck length is shape data, not an animation param, so it works across every animation and blend. Note that `pose()` reads the global `CHARACTER.shape`. In Mixmo you may prefer to pass shape in, or treat it like the other characters' shape data.
3. **Clothes:** draw-only toggles `opts.jersey` / `opts.shorts`. Jersey = open-ended tube with a hole-pattern `alphaMap` (alphaTest 0.5, DoubleSide) + gold trim + shoulder straps. Shorts = pelvis tube + thigh tubes with trim. The skeleton is unaffected.
4. **Materials (draw-only):** procedural reticulated-giraffe canvas texture (seeded Voronoi, tileable) for `skin`, plain cream `skinLight` for lower limbs/belly, plus `hoof`, `mane`, `ossicone`, `eye`, `nose`, `jersey`, `strap`, `shorts`, `trim`, `ball` (canvas basketball texture). Map these keys onto Mixmo's material system.
5. **Coat profiles, blue spots + undo/redo (2026-11-15):**
   - `CHARACTER.look = { spotBrown, spotBlue }` and `CHARACTER.coatProfiles` (data). The defaults are **1 · Classic** (the original reticulated look) and **2 · Sparse back spots** (fewer, bigger, further apart, mostly on the back). Each profile is `{ name, look:{blue, hex}, spots:{count, size, gap, spacing, backBias, wobble, seed} }`. `size >= 200` means "fill the cell". The user may send new hex values or profile JSON to paste into the defaults.
   - Coat generator `buildCoat(spots)` (draw side): a jittered grid of `count` candidates, shuffled, kept with probability `1 - backBias*(1 - (1+cos 2πu)/2)`, dropped if closer than `spacing`. Each pixel is a spot when it's within the nearest centre's (wobbled) radius and at least `gap` from the cell edge. `paintCoat(hex)` recolours it without rebuilding. The texture repeats `(1, 1.5)` and x distances are scaled 1.5 so spots look round.
   - **Back-facing UVs:** `tube()` / `ball()` now orient each mesh with a full basis so texture u = 0 faces the character's back (`BACK = -body.fw`, set each frame). Any Mixmo port of the renderer must keep this, or backBias has no meaning.
   - UI (in a collapsible "Coat profiles" section): select, New (copies current), Delete (two-tap in-page confirm, last one protected), Name, six sliders, Share (copies the profile JSON and shows it in the box, for pasting to Claude), Import pasted (one profile, an array, or `{profiles:[...]}`), Restore defaults (two-tap). Saved in localStorage `giraffeBaller.coatProfiles.v1` (try/catch).
   - **Undo/redo** copies the user's Pokemon recolour editor (artifact 5Y5TiQxHk4uZ4u7qXgjQAq): a JSON snapshot of all profiles before every change, 60 steps, new change clears redo. Slider drags and the colour picker preview live (`input`) and become ONE step on release / picker close (`change`, with `blur` as backup). ↶ Undo / Redo ↷ buttons, hidden 72px corner taps at the bottom-left/right of the view whose 48px icon flashes (greyed when there's nothing to step to), Cmd/Ctrl+Z / Shift+Z / Y, skipped while typing in text fields. If Mixmo has its own history, fold these snapshots into it.
6. **Draw pool:** immediate-mode mesh pool (meshes reused by call index; cylinder geometries cached by radius pair). Swap for Mixmo's own tube/ball renderer if it has one.

## Known compromise (user was told)

The spec fixes height ≈156 with hips at 78, which leaves 78 units for torso + neck + head. A real giraffe's hips sit far lower relative to height, so at the default neck (44) the neck is shorter than true giraffe proportion. The neck slider at ~90–100 gives real proportions but makes it taller than 156.

## Verification done

Headless Node test over 400 phases × 9 animations × neck lengths 18/44/100:
- bone-length error ≤ 3e-14 (legs, arms, neck)
- planted-foot slide 0.000 per step, toes never below ground
- no NaN, `pose()` deterministic, every animation has the same 37 keys
- Playwright + SwiftShader screenshots of idle, jump-shot release, and dribble drive at neck 100: all render correctly, three.js loads, no page errors

If three.js fails to load, the demo shows an in-page message and falls back to a 2D side view (not needed in Mixmo).

## Suggested integration steps

1. Paste the DATA + POSE slice into Mixmo's character registry as a new character ("Giraffe Baller"). Rename helpers (`add`, `sub`, `rot`, `ik2`…) if they clash with Mixmo's.
2. Wire its `modes` into Mixmo's animation menu/soundboard and reuse Mixmo's existing blend and travel code (the param format already matches the spec).
3. Port `draw()` onto Mixmo's tube/ball renderer and add the material keys. Expose Jersey/Shorts toggles and the neck slider in the character panel.
4. Host `ballPose()` as a per-character prop hook (or drop it).
5. This is a large change, so per the user's rule run the golden-frame tests (`golden.py` / `golden2.py`) afterwards. Existing characters' frames should be unchanged. Record new goldens for the giraffe if wanted.
6. Per the user's standing instruction, don't republish the Mixmo artifact unless they ask.
