# Pooltoy Water Lab: handover for the Mixmo merge (2026-11-14)

From the session of 2026-11-13 / 14 (GLB textures, water surface on GLB models, GLB plan). This session makes no
more edits to the lab.

## 0. What is handed back, and what isn't

| File | State |
|---|---|
| `pooltoy-water-lab.html` | **The latest.** Identical to the published artifact "Pooltoy Water Lab", version `1794531419-40b0` (https://claude.ai/artifact/UenLaKS9KSEpYrK8Xx1jkY), checked byte for byte against my copy today. Nothing half-built in it. |
| `glb-water-tests.zip` | New (2026-11-13): `glb_tests.py` and a README. |
| `pooltoy-glb-plan.md` | New (2026-11-13), in the project. Unchanged since. |
| `glb-texture-compat.md` | New (2026-11-13), in the project. Unchanged since. |
| `pooltoy-lab-handover.md` | This note. |
| `lab.py`, `mixmo-tests.zip`, `roadmap.md` | **Not in this session**, so not changed and not handed back. Use the copies from the earlier sessions. Section 7 has the lines to add to `roadmap.md`, and I suggest putting `glb-water-tests/` into `mixmo-tests.zip`. |
| `pooltoy-deflate-plan.md` | **Not changed.** Its section 8 (P3-0) is the last plan update; section 1 below says what came after. Section 7 has lines to add to it. |

Also made in this session, separate from the lab and not part of the merge: the **GLB Texture Lab** artifact
(https://claude.ai/artifact/QMEtXSGaF96WD3JmJ6oRWy), a probe, texture-loading test and texture re-encoder.

## 1. What's built, and what changed since the last plan update

The last plan update is `pooltoy-deflate-plan.md` section 8, "P3-0 built". Since then, three changes to the lab, all
in the GLB model path (the tube toy and the Capsule are untouched):

1. **Textures load in the chat preview** (`glbImages`, 2026-11-13). The probe on the iPhone found that the preview
   blocks `blob:` requests, and fetching a `data:` address fails both there and in published artifacts. The old
   fallback re-fetched each picture as a `data:` address, so it failed too. Now each embedded picture is decoded
   straight from its bytes: `createImageBitmap(Blob, {premultiplyAlpha:"none"})` first, which worked everywhere
   tested, then an `<img>` given a `data:` address (loads everywhere, unlike fetching one), and three.js's own path
   last. The texture gets `flipY=false` and its `mimeType`, as three.js's reader does.
2. **One container per triangle** (`glbBake` step 8, 2026-11-13). A triangle whose corners belong to different parts
   takes the part most of its corners are in (the body if all three differ). The corners it shares are copied.
   Each vertex now carries two numbers: `cid`, its own part, used for the squash (Flat), so the skin stays closed;
   and `wid`, its triangle's part, used for the water (`MESH_VS` looks the surface up by `wid`). This fixed the
   blended light-blue band across the thighs. Pieces now carry their own `uv` (Float32 copy) and `index` (Uint32).
3. **The surface is trimmed to the real skin** (`FRONT_FS`, `glbFront`, `IN_MESH`, 2026-11-13). Before each picture
   of a GLB model, a pass draws the water's inner skin, front walls only, into its own picture (`GLB3.rt`, the size
   of the drawing buffer). It records the distance from the camera (16 bits, over `cam.far` = 3000) and the part
   (`wid`). The surface pass keeps a point only if it lies behind that wall and the wall belongs to the same part.
   Where another part's wall is nearest (a belly in front of a thigh), it falls back to the old check against the
   hidden tubes (`insideShape`). These meshes are on camera layer 1, so the main picture never draws them.
   **The mesh is now drawn six times a picture** (far wall, water front, water back, near-wall depth, near-wall
   colour, front-wall pass). It used to be five.

The water maths isn't touched by any of them. Same readout before and after with the fox at 45%: 108.2 L room,
body 8%, head 0%, arms 0%, tail 29%, legs 96%.

## 2. Known bugs, and things noticed but not fixed

- **The readout says "69,954 tri x 5 passes"**; it is six now (both the full readout and "FPS only"). *(Fixed in the merge, M1: `mixmo-pooltoy-merge-plan.md` section 9.)*
- **Rooms and levels on a GLB model come from the hidden tubes, not the mesh.** The tubes are thinner than the
  model, so a leg reads 96% full while it looks nearly full to the hip. Plan: P3-a (`pooltoy-glb-plan.md`).
- **Where one part's wall is in front of another's**, the surface uses the old tube check, so the old trimming
  (gaps, straight edges) can still show there, e.g. a thigh's surface seen through the belly.
- **Ragged water at fur spikes and inner layers** (the fox's chest and tail fluff), most visible mid-flip.
- **Ears, fingers and hair** hold no water but are still cut by their part's surface, so water can show in an ear
  upside down.
- **Flat on a GLB model:** the drawing squashes round each vertex's own stretch, but the water maths uses one
  direction per container, so the level is approximate on the head.
- **The front-wall picture isn't freed by Remove the model** (`glbRemove` leaves `GLB3.rt`). One render target, kept
  for reuse. It is freed on reload.
- **Draco or KTX2 models:** the lab's GLB reader has no Draco or KTX2 loader set, as far as I read it. Even with one,
  both need Web Workers, which the chat preview blocks (probe, `glb-texture-compat.md`).
- **The GLB model stands still in its rest pose**, moved as one piece. Bones moving is P3-c.
- Carried over from the plan, not looked at again: landing-bowl fins mid-flip (P2-b note); the "never past levelling
  out" limit in `flows` is skipped when a limb is full (P2-a note); pouring from empty fills one leg before the
  other.

## 3. Tests

**`lab.py` was not run in this session** (the file isn't here). Its last recorded result is from the P3-0 build
(2026-11-13, `pooltoy-deflate-plan.md` section 8): 0 failures, including `--glb` with both models. Today's three
changes are drawing-only and `lab.py` doesn't draw. But `--glb` goes through `glbLoad`, which runs the changed
`glbImages` and `glbBake`, so **run it first thing in the merge session**:
`python3 lab.py pooltoy-water-lab.html` and `--glb`.

What `lab.py` covers, per the plan (35 checks after P2-b):
- every test move with own limbs and with one shared surface;
- no bad numbers;
- settles flat after the Test run and after a hard shake;
- water constant (and, since P2-a, water + air = room, inside + spilled constant);
- the Capsule;
- the P2-a amounts (real litres, the slider pours once);
- Flat (limits, water constant, the air coming back);
- `--save` / `--against` (compare the Test run between two copies);
- `--unit` (count every part 1:1 as before P2-a);
- `--glb` (each model loads, every container has room, 45% poured exactly, Test run and shake constant, 10% at
  Flat 1).

**`glb_tests.py`** (in `glb-water-tests.zip`), last run 2026-11-13 16:26 SGT, test browser:
- Current lab: **PASS** normal, **PASS** with the chat preview's limits faked (`blob:` broken, `fetch(data:)`
  refused). 0 failures.
- The lab from before the texture fix: **FAIL** with the limits faked ("3 of its pictures (textures) couldn't be
  read"). So the test catches the bug.
- It also saves screenshots from above, front-low and the tail, to compare the water surface by eye.

## 4. iPhone frame rates I have

| Date | Lab | On screen | fps |
|---|---|---|---|
| 2026-11-12 | after P2-a, tube toy | Test run | 58, usually 59 to 60; dips to 55 for about a second on a button press (from the plan) |
| 2026-11-13, 08:37 SGT | after the texture fix, **five passes** (before the front-wall pass) | Baller Fox GLB, standing still (Stop), 45% water, readout "FPS only", three close camera angles | 45, 53, 56 (your screenshots, claude.ai in the browser) |

**Not measured yet:** the fox with six passes (the current lab); the P2-b review (Capsule at Flat 0, 0.5 and as
flat as it goes).

## 5. Decisions waiting for you

From `pooltoy-glb-plan.md`:
1. P3-a: switch the GLB water maths from tubes along the bones to balls packed into the measured mesh?
2. P3-b: water drawn from the mesh (A) or from the balls (B)? I suggested building both on a switch.
3. P3-c: what moves him first, the lab's own moves or the file's own animations?
4. The order: P3-a and P3-b before P2-c, or P2-c first? (P2-c was named next on 2026-11-13.)
5. Your iPhone fps with the fox at six passes. It decides how much pass-cutting P3-b needs.

Also open:
- The P2-b review fps (above).
- P2-w's two questions, if WebGPU comes back: one drawer or two; WebGPU on an iOS 26 iPhone.
- How cartoony P2-k's stretch is (when it is built).

## 6. Notes for the merge

### 6a. Code that came from Mixmo

Going by the lab's own comments (I don't have Mixmo.html in this session, so I couldn't diff):
- **Rig matcher**: `boneKey`, `MD_SIDES`, `MPRESETS` (Baller Fox, Female sergal, fox_015), `MD_PARTS`, `mdlGuess`,
  `mdlRig`. Marked "copied from Mixmo.html, 2026-11-13". **I didn't change it.** Diff it against Mixmo's to be sure
  the P3-0 session didn't either.
- **Game mode** (keys, floating joystick, flick about-turn, stick-spin secret; "from Mixmo"): `game`, `GKEYS`,
  `GSPRINT`, `GWALK`, `SPD`, `TR_WALK` / `TR_RUN` / `TR_REV`, `STICK`, `gameInput`, `stickSpinStep`, `gameStep`,
  `gameReset`, `modeUI`. **I didn't change it.** It drives the lab's own `B` (`speedT`, `headT`, `tr`, `spin`) and
  reads `cam.yaw`, so it is wired to the lab's body, not to Mixmo's characters.
- **GLB loading**: `glbLoad` is "as Mixmo does": three.js and `GLTFLoader` from jsDelivr (`three@0.170.0/+esm` and
  `.../GLTFLoader.js/+esm`, one copy of three.js) and the file checked by its first bytes. **Changed:** the texture
  plugin `glbImages`, which is the lab's own (registered as `pwlab_images`), and `glbBake` step 8 (section 1).
  **Mixmo's own GLB reader still has the `blob:` texture problem in the chat preview** and needs the same
  `createImageBitmap` fix (P3-d).

### 6b. Names that could clash

The whole lab script is one `(function(){"use strict"; ... })()`, so none of these are global. Only `window.LAB` is.
They clash only if the code is pasted into Mixmo's own scope.

- **Most likely to clash** (short or generic): `$`, `S`, `DEF`, `KEY`, `B`, `W`, `G`, `HC`, `SKIN`, `CO`, `CS`, `NC`,
  `cam`, `camReset`, `R3`, `draw`, `pose`, `frame`, `ui`, `save`, `view`, `ptrs`, `game`, `TOY`, `XF`, `SL`,
  `sliders`, `last`, `paused`, `RATE`, `FPS`, `add`, `sub`, `mul`, `dot`, `cross`, `norm`, `clamp`, `rotX`,
  `smoother`, `hexRGB`, `msg3`, `segInit`, `hintUI`, `dragMode`, `STICK`, `SPD`, `wrapA`. The rig matcher names
  (`boneKey`, `MPRESETS`, `mdlRig`, `mdlGuess`, `MD_SIDES`, `MD_PARTS`) are Mixmo's own, so they will collide by
  design: keep one copy.
- **All top-level names in the script:** KEY DEF S save add sub mul dot cross norm rotX clamp smoother hexRGB G HC
  SKIN DESC desc GLBM buildToy LIFT TN LTOY buildLift liftTable measure liftAt TR_DEF B jump drop flip turn stepBody
  makeXf W NC ALLC CO CS setContainers ROOM AIR SPILL PEND FILLSEEN UNITKF CURSEEN SMIN FLW flatWS flatDet FLX FLZ sqz
  setFlat flatMax flatOn curRoom shared DAMP0 depthF swing WN WR WDX WHR WSL WV wavesOn waveClear waveStep waveBump
  waveFrame waterStep ballsFrom evalSet volAt solve flows pour waterNow amounts FLATSYNC flatStep fillMax levels
  setSpeed SEQ seq seqLabel seqStep seqStop R3 cam camReset MAXT MAXB SQZ_GLSL TUBE_VS BALL_VS WATER_GLSL WATER_FRONT
  WATER_BACK UNSQ_GLSL IN_TUBE IN_BALL SKIN_FS msg3 r3load r3init WALPHA waterAlpha VW VH draw boneKey MD_SIDES
  MPRESETS MD_PARTS mdlGuess mdlRig GLB_H GLBU glbBake MESH_VS MSKIN_FS GLB_SEG IN_MESH FRONT_FS glbMeshes GLB3
  glbFront glbDraw GLTF_URL glbMsg glbLoad glbImages glbRemove glbParts HSTEP last accum paused RATE frameN TOY fpsT
  fpsN FPS XF pose frame lastTxt ui segInit SL sliders slSync flatUI dragMode hintUI view ptrs camAxes pxWorld pUp game
  GKEYS GSPRINT GWALK SPD TR_WALK TR_RUN TR_REV wrapA typingIn unpause STICK stickZone stickEl knobEl STICK_R
  stickRelease gameInput STICKSPIN WIND REV GCLK GHIST stickSpinStep gameStep gameReset modeUI
- **Element ids:** app top view cv readout msg3 vTop pause dragBtn stickZone stick stickKnob hint row1 speedSeg bSpin
  bFlip row2 bL bR bJump bDrop bTest split bot modeSeg gameTip shapeSeg glbBox glbPick glbDel glbFile glbMsg glbParts
  slLook cSkin cAccent cWater roSeg slWater fsFlat slFlat flatNote tuneR slWave limbSeg slR freshGo freshAsk freshYes
  freshNo.
- **CSS that styles the whole page:** `html, body` (overflow hidden, 100% height), and bare `button`, `fieldset`,
  `legend`, `h1` and `input[type=range]` rules. Classes: `.row .seg .tb .lbl .sl .rs .val .crow .moves .on .changed
  .anim .gameOnly .fresh .show .dragging`, plus `html.game` and `html.fine`.
- **Storage:** `localStorage` keys `pwlabSettings` (all of `S`) and `pwlabSplit` (the divider). "Start fresh" deletes
  every key starting with `pwlab`.
- **Global listeners:** `keydown`, `keyup` and `blur` on `window` (Game mode), `visibilitychange` on `document`.
  Its own `requestAnimationFrame` loop (`frame`).
- three.js: the lab's mesh passes use **camera layer 1** for the front-wall pass. If Mixmo uses layers, pick another.

### 6c. State the water carries from frame to frame (for rewind and scrubbing)

**Carried state** (save all of this to restore exactly):
- **The body's motion, `B`:** x, z, head, headT, omega, spin, speed, speedT, phase, amp, bobNow, y, vy, vm (ground /
  push / air / rise / hold), mt, pushA, pushD, sq, sqv, pitch, flip {t, dur, from, to}, up, sh, shv, grab, tr, init,
  P, V, vel, acc, W. `B.acc` is smoothed over 35 ms and `B.P` / `B.V` are last step's position and speed, so they're
  history, not just current values.
- **The surface, `W`:** n, k, ks, kz, kzv, c, A, agit, geff, hz, D2, rip.
- **Each container, `CO[i]`:** n, vn (the surface's swing speed), c (the level, also Newton's start), V (water), A
  (the bowl centre, smoothed over 0.25 s), L and depth (slosh size, from last frame), fl (flatness; fw, fs and det
  follow from it via `setFlat`). Recomputed every frame, no need to save: lo, hi, full, ctr, area, on, dirty. Set
  per body: kf, room. Per pose: ax, az. `ALLC` is the same for "One shared".
- **Amounts:** `ROOM`, `AIR`, `SPILL`, `PEND`, `FILLSEEN` (the slider value last poured; a different `S.fill` pours
  the difference), `CURSEEN` (the room last frame, for the air that follows Flat), `UNITKF`.
- **Waves, `WV`:** the grids `h` and `v` (the real state), `u1` (the grid's axis, carried from frame to frame so the
  pattern doesn't jump), amp, on. Recomputed per frame: m, f, cnt, mx, my, mr, o, ox, oy, u2, px (the texture).
- **Settings that the rules change:** `S.flat` and `S.fill` can be lowered by `flatStep` / `levels` (the water holds
  him open), signalled by `FLATSYNC`.
- **Timing and input:** `accum` (leftover sub-step time), `HSTEP` = 1/240, `paused`, `RATE`; the Test run `seq` {t, i}
  and `seqLabel`; Game's `GKEYS`, `STICK`, `STICKSPIN`, `WIND`, `REV`, `GCLK`, `GHIST`.

**Set once per body** (rebuild, don't save): `LIFT`, `TN`, `LTOY` (`buildLift`), `DESC.glb`, and the GLB bake `GLBM`
(pieces with P, N, cid, wid, axp, ft, fe, uv, index; the inside shape {T, Bl, Po, X}; axes, chains, radii). `GLB3.grp`,
`GLB3.rt` and `GLBU` are drawing data, written every frame from `CO`.

**Watch out for replays:** the motion and the surface swing run in fixed 1/240 s steps, but `levels(dt)` (pouring,
flows between parts, flatness, the wave mask) and `gameStep(dt)` run once per frame with that frame's length. So
the same input at a different frame rate gives a slightly different result. For an exact rewind, record each frame's
`dt`, or step it the way `LAB.step` does.

### 6d. The `window.LAB` hooks

All of them, as the lab defines them:
- Live objects: `S`, `B`, `W`, `CO`, `WV`, `cam`, `DESC`, `R3`.
- Functions: `amounts()`, `flatMax`, `flatWS`, `draw()`, `glbLoad(buf, name)`, `glbRemove()`, `waterStep`, `levels`,
  `jump`, `drop`, `flip`, `turn`, `setSpeed`.
- Getters: `GLBM`, `seq`.
- `unitFactors(on)`: count 1:1 as before P2-a, then restart.
- `step(n)`: n steps of 1/240 s, with `gameStep` every 4th, then `pose()` and one `levels(n/240)`.
- `game`: {STICK, GKEYS, gameInput, gameStep, modeUI, REV, STICKSPIN}.

From the plan's description, `lab.py` relies at least on `step`, `amounts`, `unitFactors` (`--unit`), `glbLoad`
(`--glb`), the settings in `S`, the moves (`jump`, `drop`, `flip`, `turn`, `setSpeed`), `seq` (the Test run) and
`CO` / `W` / `WV` for its checks. It also stops the page's own frame loop. Check its source for the exact list; the
merged file should keep a `window.LAB` with the same shape, or `lab.py` has to change with it.

### 6e. Where the rules end and the drawers and panel begin

**Rules** (no page elements, no three.js): the maths helpers; the body description `DESC`; `buildLift` /
`liftTable` / `measure`; the motion `stepBody`, `makeXf`, `jump`, `drop`, `flip`, `turn`; the water (`setContainers`,
`setFlat`, `flatMax`, `swing`, `waveStep`, `waveBump`, `waterStep`, `ballsFrom`, `evalSet`, `volAt`, `solve`,
`flows`, `pour`, `amounts`, `flatStep`, `fillMax`, `levels`); the Test run `SEQ` / `seqStep`.

**Drawers:** the tube drawer (`r3load`, `r3init`, `draw`, `waterAlpha` and the GLSL strings) and the mesh drawer
(`glbMeshes`, `glbFront`, `glbDraw`, `MESH_VS`, `MSKIN_FS`, `IN_MESH`, `FRONT_FS`).

**Panel and input:** `segInit`, the sliders (`SL`, `sliders`, `slSync`, `flatUI`), `ui()` (readout and lit
buttons), the view's pointer handling (`ptrs`, `camAxes`, `pxWorld`, `pUp`: orbit, zoom, and "shake him", which
writes `B.grab`), Game mode, Start fresh, and the `frame` loop.

**Still tangled:**
- `buildToy` holds both the toy's shape and its walk animation (legs, arms and tail swing by `B.phase`).
- `waveFrame` (called from `levels`) also writes the wave texture bytes (`WV.px`, `WV.tex`) for the drawer.
- `flatStep` / `levels` change the settings (`S.flat`, `S.fill`) and raise `FLATSYNC`; `ui()` then moves the slider
  and saves.
- `S` mixes rule inputs (fill, zeta, slosh, climb, surge, limbs, flow, wave, flat) with drawing and panel settings
  (alpha, skin, accent, water, wa, readout, mode, shape).
- `glbBake` makes both the water's inside shape (and `DESC.glb`) and the mesh drawer's buffers, and it needs
  three.js (bone transforms, vectors) to do it.
- `glbLoad` mixes loading, panel messages, baking, building the drawer's meshes and clicking the Body button.
- `pose()` builds the rules' balls (`TOY`, `CS`) and also sets `FLX` / `FLZ`, each container's `ax` / `az`, and `XF`,
  which the mesh drawer reads.
- `draw()` reads `CO`, `W`, `WV`, `B` and `S` directly; Game mode reads `cam.yaw` (the drawer's camera) for its
  directions.

## 7. Lines to carry over

Into `roadmap.md` (Pooltoys track / P3):
- 2026-11-13: GLB textures load in the chat preview (decoded with `createImageBitmap` from the bytes; findings in
  `glb-texture-compat.md`); the GLB water surface is trimmed to the real skin (front-wall pass, six passes) with one
  container per triangle. P3 plan written: `pooltoy-glb-plan.md` (P3-a to P3-e, five open questions).
- Files: `pooltoy-glb-plan.md`, `glb-texture-compat.md`, `pooltoy-lab-handover.md`, `glb-water-tests.zip`.
- Rule for test models and future pooltoy models: PNG or JPEG textures, no Draco, no KTX2 (the preview blocks Web
  Workers).

Into `pooltoy-deflate-plan.md`, section 8, after "P3-0 built": "Fixed 2026-11-13: textures in the chat preview;
blended band at the joints (one container per triangle); surface trimmed to the real skin (six passes). Rest of P3:
`pooltoy-glb-plan.md`."
