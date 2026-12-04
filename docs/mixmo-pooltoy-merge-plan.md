# The Pooltoy Water Lab moves into Mixmo: plan (2026-11-14, updated the same night; not built)

Written from `pooltoy-lab-handover.md`, the lab as handed back (byte-for-byte the published "Pooltoy Water Lab",
version `1794531419-40b0`), `Mixmo.html` (the same file as in `mixmo-tests.zip`), `lab.py` and the plans. Sizes are
estimates. Each step has what gets built, how to tell it is done, and what it waits for.

## 0. Decided (user, 2026-11-14)

- **First the lab goes in as its own character (A), then the water goes onto Mixmo's own characters later (B).**
- **The lab stays as its own app, the test bench.** Water work keeps going there, and Mixmo gets a copy of it.
- **The lab's other session has packed up.** Its files are the latest. It makes no more edits.
- **Mixmo's top bar and Game mode control the pooltoy.** There is one set of controls, not the lab's own buttons.
- **Each imported GLB model has a toggle: pooltoy or not.** Off by default, so a model loads as it does today.
- **Pooltoys and normal characters can be shown side by side** in the same scene. This is the big change from the
  first version of this plan: the pooltoy is drawn in Mixmo's own 3D scene, not in a view of its own.
- **Several pooltoys at once** are wanted (M5).
- **The tube pooltoy can be a side dancer:** it copies the main sergal's pose beside him, as GLB models do today
  (M4b).
- **Animations only pooltoys have** (later: deflating, Press him, Pop, the pile) are viewed with the pooltoy on his
  own: choosing one shows only him (M3).
- **Rewind can come later.** Scrubbing is greyed out for pooltoys until its step is built.
- **Texture painter and sculptor: separate apps first** (section 7).

## 1. What I found that shapes the plan

- **One three.js.** Both files load `three@0.170.0/+esm` and its GLB reader from the same address, so the browser
  keeps one copy.
- **The lab's code is already boxed in.** Its whole script sits inside one `(function(){ ... })()`. Only `window.LAB`
  gets out. So its short names (`S`, `B`, `W`, `CO`, `cam`, `draw`...) can't clash with Mixmo's.
- **But its page clashes.** 15 element ids are the same in both files: `app top view cv bot split stickZone stick
  stickKnob hint gameTip freshGo freshAsk freshYes freshNo`. (The lab's layout was copied from Mixmo.) Its CSS also
  styles the whole page (`html, body`, bare `button`, `fieldset`, `legend`, `h1`, `input[type=range]`). And it uses
  the same `html.game` class as Mixmo, where that class means something else: in Mixmo it hides `.anim`.
- **Keys.** Both listen on `window` for Space and the game keys. Only Mixmo's may answer inside Mixmo.
- **Two renderers today.** The lab's has a stencil buffer and an opaque sky colour. Mixmo's has shadows, fog and toon
  materials, and no stencil. Side by side means **one renderer, one scene, one camera**: Mixmo's, with a stencil
  buffer added. The lab already draws everything in one scene, with draw order set per pass (`renderOrder`), plus one
  extra picture before the main one for a GLB model (the front-wall pass, on camera layer 1). That fits into Mixmo's
  scene as it is.
- **One pooltoy at a time, today.** The lab keeps one pooltoy's state in its own variables (`B`, `W`, `CO`, `WV`, the
  amounts, `GLBM`). Several pooltoys at once means turning those into one set per pooltoy (step M5).
- **The pooltoy's motion.** The lab's water reads how its body moves from `B` (position, speed, acceleration, turning,
  up). The lab moves `B` itself (`stepBody`). In Mixmo a pooltoy model is placed by Mixmo instead (Beside him / In his
  place, Statue / Copies his moves), so `B` has to be filled from the model's place in the scene.
- **The rig matcher is identical in both** (`boneKey`, `MD_SIDES`, `MPRESETS`, `MD_PARTS`, `mdlGuess`, `mdlRig`:
  checked line for line). Mixmo keeps one copy.
- **Mixmo already handles several models** (a card each). **Its GLB reader still has the `blob:` texture bug** in the
  chat preview.
- **Rewind.** Mixmo records every frame for scrubbing. The lab's water carries a lot of state from frame to frame
  (handover 6c), and part of it runs once per frame with that frame's length.
- **`lab.py`** (now attached) drives the lab through `window.LAB` with three.js blocked, and clicks the lab's own
  buttons by id (`#shapeSeg`, `#limbSeg`, `#bTest`, `#slWater`). Inside Mixmo those ids get a prefix, so it needs a
  `--mixmo` flag.
- Size: Mixmo 288 KB + the lab 118 KB, about 410 KB as one file.

## 2. The order at a glance

| Step | What | Size | Waits for |
|---|---|---|---|
| M0 | Baselines: every test run on today's files | small | nothing |
| M1 | The lab's code becomes a "pooltoy block" that runs on its own or inside Mixmo | medium to large | M0 |
| M2 | One renderer: the pooltoy drawn in Mixmo's 3D scene | medium | M1 |
| M3 | Pooltoy in the character menu, driven by the top bar and Game mode | medium | M2 |
| M4 | GLB models: the texture fix and a Pooltoy toggle on each model, side by side with normal ones | medium | M2 |
| M4b | The tube pooltoy as a side dancer: copies the main sergal's pose | medium | M3 |
| M5 | Several pooltoys at once | medium to large | M3, M4 |
| M6 | Tests kept, iPhone fps, publish | small | M3 to M5 |
| M7 | Rewind and scrubbing for pooltoys | medium | M6 |
| B | The water as a 3D look on Mixmo's own characters (the rest of P1) | large | P3-c, M6 |

M3 and M4 don't depend on each other. M4b and M5 can go in either order; with both, the tube pooltoy can dance beside
the sergal next to GLB pooltoys.

## 3. The steps

### M0: baselines (small)

- Run on today's files and write the results down: `lab.py` and `lab.py --glb` on the lab (the handover asks for this
  first: the texture fix and the bake changed after `lab.py` last ran); `glb_tests.py`, normal and with the chat
  preview's limits faked; Mixmo's `golden.py` (470), `golden2.py` (944), `full.py`, `rewind.py`.
- Save the lab's Test run (`lab.py --save`) and a few pictures (toy, Capsule at Flat 0.5, fox from above) to compare
  against at every later step.

Done when: every result is written down, and every failure (if any) is known before anything changes.

### M1: the pooltoy block (medium to large)

The idea: **the same code in both files**, so the lab stays the test bench and Mixmo gets an exact copy.

All built in the lab first:
- **Markers** round the lab's script, CSS and panel: `POOLTOY BLOCK begin / end`, with a version.
- **A host setting** at the top of the block. With no host (the lab on its own), everything works exactly as today.
  Inside Mixmo, the host gives:
  - **an id prefix** (`pt_`): the block's `$` and its `querySelector` calls look inside its own root element only;
  - **its own class names** (`pt-game`, `pt-fine` on its root, not `game` / `fine` on `<html>`);
  - **an on/off switch**: off means it does no work and ignores keys;
  - **the root element** for its panel;
  - **the renderer, scene and camera to draw with** (instead of making its own), and when to draw its extra picture;
  - **where the body is** (next point).
- **Motion from outside.** The lab's own walking (`stepBody`) stays for the lab and for the tube pooltoy in Mixmo.
  For a model placed by Mixmo, the host hands over its place each frame (position, heading, up), and the block works
  out speed, acceleration and turning from that, as it does now from `B`.
- **One frame step from outside.** Inside Mixmo the block's own frame loop never runs; Mixmo's loop calls its step
  and its draw.
- **The CSS is scoped to its root.** The `html, body` rules stay in the lab's own page, outside the block.
- **The rig matcher and the lab's Game mode stay outside the block.** The lab keeps them; inside Mixmo the block uses
  Mixmo's.
- **The readout fix** from the handover: "x 5 passes" becomes "x 6".
- **`pt_sync.py`**, a new script: copies the block from the lab into Mixmo, and fails if the copy in Mixmo was edited
  by hand. One rule from then on: **the block is only ever edited in the lab.**

Done when:
- The lab on its own: `lab.py` 0 failures, its Test run identical to M0's (`--against`), pictures pixel-identical.
- `pt_sync.py` puts the block into a copy of Mixmo, and Mixmo with no pooltoy is unchanged: golden 470 / golden2 944,
  `full.py` 0 failures, `rewind.py` clean.

### M2: one renderer (medium)

What gets built:
- **Mixmo's renderer gets a stencil buffer.** Nothing else about it changes.
- **The pooltoy's meshes go into Mixmo's scene**, drawn after everything solid (they're see-through), in the lab's
  pass order. A GLB pooltoy's extra front-wall picture is drawn just before Mixmo's main picture, on a camera layer
  Mixmo doesn't use.
- **Mixmo's camera and lights.** Orbit, zoom and pan are Mixmo's. The pooltoy's own sky colour is dropped: it stands
  in Mixmo's world, with Mixmo's ground and fog.
- **Shadows:** the pooltoy keeps its own soft shadow on the ground for now. It doesn't cast into Mixmo's shadow map
  (its shaders are custom). Worth a look once it can be seen next to the sergal.
- **Size:** the water rules keep working in the lab's units (150 tall). The pooltoy is scaled into Mixmo's scene,
  where 1 unit = 1 cm. The readout's litres say which size they're for.
- **2D renderer:** the pooltoy is 3D only. With Renderer set to 2D it shows a short note in the view.
- **Mixmo's "nothing changed, keep the last picture" saving** (`powerSig`) has to count a moving water surface as
  a change, or the water freezes on screen while he stands still.

Done when:
- Mixmo's pictures with no pooltoy are pixel-identical to M0's (3D, each character).
- A test pooltoy beside the sergal in one picture: both correct, the sergal seen through the pooltoy's skin.
- The fox's fps in Mixmo matches the lab's own (test browser, by number of passes; the phone in M6).

### M3: Pooltoy in the character menu (medium)

What gets built:
- **"Pooltoy"** joins Sergal (3 Legs), Sergal (regular) and Robot in the character menu: the lab's tube toy (and the
  Capsule, under its Look).
- **Mixmo's top bar drives it:** Pause and the 1x / 1/2 / 1/4 speed; Turn 90 left / right, 180 and Spin; Flip. The
  **animation menu** lists its moves: Stand, Walk, Run, plus Jump, Drop and Test run.
- **Game mode is Mixmo's:** one stick and one set of keys steer him.
- **Its panel** (Look, Water, Deflate, tuning) takes the place of the character panels below, the same way Mixmo
  already shows and hides panels per character. The lab's own button rows aren't shown in Mixmo.
- **Saved settings:** the pooltoy keeps its `pwlab` keys. Mixmo's "Start fresh" clears those too (today it clears only
  `mixmo` and `tripod` keys).
- **Scrubbing** is greyed out for him, with a short note why (until M7).
- Imported models (normal or pooltoy) can stand beside him, as beside any character.
- **Animations only pooltoys have** go in his animation menu, marked as his own. The first is the lab's Test run;
  P2's deflating, Press him, Pop and the pile join as they are built. **While one of these plays, he is shown on his
  own**: side dancers and models step out of the picture, and come back when a shared animation (Stand, Walk, Run...)
  is chosen again.

Done when:
- Pooltoy works as in the lab: Test run, Flat, Water, the Capsule, every move from the top bar and the stick.
- Back and forth between Pooltoy and the sergal ten times: no errors, no doubled key presses, goldens unchanged.
- `lab.py --mixmo` (new flag: chooses Pooltoy first, finds the controls by their new names) gives the same numbers
  as on the lab.

### M4: GLB models, pooltoy or not (medium)

What gets built:
- **Mixmo's GLB reader gets the texture fix** (each picture decoded straight from its bytes with
  `createImageBitmap`, as the lab's `glbImages` does). Needed anyway: imported models are grey in the chat preview
  today.
- **A Pooltoy toggle on each model card**, next to Where and Pose: **Normal / Pooltoy**. **Normal by default**: it
  loads and draws exactly as today.
- **Pooltoy:** the model is baked (as the lab does), and drawn see-through with water inside, **in the same scene**,
  beside the main character and any normal models. Toggling back to Normal brings back its own materials, unchanged.
- **Where and Pose still apply.** Beside him or In his place. A Statue stands where it was put. **Copies his moves**
  moves the pooltoy along his path as one rigid piece: travel, turns and stops slosh the water. Its limbs moving,
  with the water following, is P3-c (and P3-d for his moves).
- **One place to load models: Mixmo's model cards.** Inside Mixmo the pooltoy's own "Choose a .glb file" isn't shown
  (the lab on its own keeps it).
- **Until M5: one pooltoy at a time.** Turning a second model to Pooltoy (or choosing the Pooltoy character while a
  model is one) turns the other back to Normal, with a line saying so.

Done when:
- The fox loads in Mixmo with textures in the chat preview (`glb_tests.py` pointed at Mixmo, both ways).
- The fox as a pooltoy beside the Female sergal as a normal model, both beside the sergal: all three correct in one
  picture.
- Pooltoy and back to Normal: the model is exactly as before (pixel compare).
- Copies his moves as a pooltoy: the water sloshes when he stops and turns; water constant.

### M4b: the tube pooltoy as a side dancer (medium)

The idea: the pooltoy copies the main sergal's pose beside him, the way a GLB model with "Copies his moves" does.

What gets built:
- **"Add a pooltoy"** in the model list, next to "Add a .glb file": it adds the tube pooltoy (or the Capsule) as a
  card with the same Where (Beside him / In his place) and Pose (Statue / Copies his moves) choices as a GLB model.
- **Copies his moves:** each frame his joint angles (hips, spine, neck and head, both arms, both legs, the tail) are
  put onto the pooltoy's own tubes, keeping the pooltoy's own lengths and shape, as the GLB models keep theirs. The
  pooltoy's own walk animation (`buildToy`) is switched off while he copies.
- **The water follows for free:** the tube pooltoy's water already runs on his posed tubes every frame (that's how
  it sloshes in the lab's walk), so his water moves with the copied pose: swinging legs, a swaying tail, a jump.
- **Which sergal:** the regular sergal, the same as the GLB models (choosing "Copies his moves" switches to him, as
  it does for a model). The 3-leg sergal and the Robot don't map onto the pooltoy's two legs; with them, a pooltoy
  stands as a Statue.
- Until M5, the dancing pooltoy counts as the one pooltoy on screen.

Done when: beside the regular sergal, the pooltoy walks, runs, turns and jumps in step with him; the water sloshes
in his legs and tail; water constant through a minute of copying; the pooltoy's tubes never change length.

This is also the first step of B (water on Mixmo's own characters): a skeleton moved by Mixmo, with the water's
inside shape following it.

### M5: several pooltoys at once (medium to large)

What gets built:
- The block's state (`B`, `W`, `CO`, `WV`, amounts, the GLB bake) becomes **one set per pooltoy**. The rules and the
  drawer are shared; each pooltoy has its own water, flatness and panel values.
- The panel shows the chosen pooltoy's water and deflate settings (tap a pooltoy, or pick it in a row of names).
- Each pooltoy on screen adds its own passes, so the fps budget is per pooltoy: the readout shows the total.

Done when: the tube pooltoy and two GLB pooltoys side by side, each with its own water level, all constant through
a Test run; `lab.py` unchanged on the lab.

### M6: tests, iPhone, publish (small)

- **Kept tests:** `lab.py` goes into `mixmo-tests.zip`, with `glb-water-tests/` and `pt_sync.py`. The README says
  which to run after what.
- **iPhone:** fps with the Pooltoy character in Mixmo against the lab on its own (toy, Capsule at Flat 1), and the fox
  as a pooltoy beside the sergal. If Mixmo is slower, the first suspects are the extra scene and Mixmo's shadows.
- Publish the "Mixmo" artifact; republish the "Pooltoy Water Lab" (with M1's changes); update `../roadmap.md` (and the
  handover's lines in its section 7).

### M7: rewind and scrubbing for pooltoys (medium; later)

- The block gets **save** and **restore** for everything in the handover's 6c list: the body's motion, the surface,
  each container, the amounts, the wave grids, the leftover step time and the Test run's place.
- Mixmo's history records each pooltoy's state every frame, **with that frame's length**, so a replay gives the same
  result whatever the frame rate.
- The wave grids are the big part. If recording them every frame is too much for the phone: every few frames, and
  step forward from the nearest one.

Done when: rewind 3 seconds and play: the same picture as the first time; scrub through a flip with the water
constant; `rewind.py` gets pooltoy checks.

### B: the water on Mixmo's own characters (large, later)

The rest of P1: the water as a "3D look" on the sergal and the others. Their tubes are drawn by Mixmo's own drawer,
so for water they'd switch to the pooltoy's tube drawer, and the hidden inside shape has to follow their moving
skeleton every frame. That is the same work as P3-c (the bones move) for GLB models, so B comes after P3-c and uses
it. A plan of its own when it starts.

## 4. How work goes on after the merge

- **Pooltoy work (P2-c onwards, P3) is done in the lab**, tested there, then copied into Mixmo with `pt_sync.py`.
- **Everything else is done in Mixmo**, as today.
- One session at a time on each file. (The two lab files drifted apart once already.)

## 5. How the GLB pooltoy plan changes

- **P3-d ("into Mixmo") is mostly done by M4:** the toggle on the model card, the shared code, the texture fix. What's
  left of it: "Copies his moves" bending the pooltoy's bones, which needs P3-c.
- **P3-c** (bones move) now has two places to show it: the lab's own moves, and Mixmo's.

## 6. Risks

- **The phone with pooltoys beside other characters.** A GLB pooltoy is drawn six times a picture; the fox is
  70,000 triangles. Mixmo's own drawing and shadows come on top. M6 measures it; P3-b's pass cuts are the fix.
- **Mixmo's "keep the last picture" saving** freezing the water (handled in M2).
- **Taps and keys answering twice.** Checked in M3.
- **`pt_sync.py` and hand edits.** The script refuses to copy if Mixmo's block was edited, so nothing is lost
  silently.
- **File size** (about 410 KB): load time on the phone, written down in M6.

## 7. New on the roadmap (user, 2026-11-14)

- **Texture painter**, a separate app first. It paints a model's texture, and could paint the pooltoy's **print
  mask** too: clear vinyl against printed ink (P3-m), which today can only come from the texture's alpha or a
  material name.
- **Sculptor**, a separate app first, made for our own models: fine-tuning the shape of the built-in characters, such
  as the sergal's body. The built-in characters are tubes today, so sculpting them needs a mesh version of their body
  first (the "sculpted bodies" of Stage 7, and L2's look). A start already exists: the ZBrush-style sculpting app
  (single-file three.js, phased).
- Both pass models to and from Mixmo as GLB files.

## 8. M0 results (2026-11-14)

On the lab as handed back and `Mixmo.html` as in `mixmo-tests.zip` (test browser):

| Test | Result |
|---|---|
| `lab.py` (the copy attached today) | 0 failures, 20 checks. Room 112.4 L, water 50.6 L, air 61.8 L. Test run saved (`toy_run.json`). |
| Mixmo `full.py` | 0 failures (worst bone change 0.00%, worst planted-paw slide 0.036) |
| Mixmo `golden.py` / `golden2.py` | 470 / 944 poses, 0 changed |
| Mixmo `rewind.py` | 0 rewound poses differ, no errors |
| Pictures (new `shots.py`) | lab toy, lab Capsule at Flat 0.5, Mixmo 3D: 3-leg sergal, regular sergal, Robot. Taken twice: pixel-identical, so they can be compared at every step. |
| `glb_tests.py` | PASS, both models, normally and with the chat preview's limits faked. Fox: 3 pieces, 69,954 triangles, 108.2 L. Female sergal: 9 pieces, 63,649 triangles, 56.1 L. Screenshots kept. |
| GLB water (new `glb_check.py`, in place of `lab.py --glb`) | 0 failures, both models: every part has room, 45% poured exactly, Test run and hard shake with the water constant and settling flat, 10% water at Flat 1 constant (legs held open at 0.82 to 0.90, the rest fully flat), back to round water + air = room. Test runs saved. Same numbers as the handover. |

Found:
- **The `lab.py` attached today is the P2-a version** (20 checks). It has no Flat checks and no `--glb`, which the plan
  and the handover describe (35 checks after P2-b). It still passes on today's lab. The newer copy seems to be lost;
  if it isn't, please attach it. Otherwise M1 adds the Flat and GLB checks back.
- **`shots.py`** (new, for the kept tests): serves three.js r170 from disk, so the pictures work offline. Test
  browsers: Playwright's waiting must poll on a timer, because the pages' own frame loop is switched off.

M0 is complete.

## 9. M1 built (2026-11-14)

Files: `pooltoy-water-lab.html` (changed), `Mixmo.html` (the block added, not switched on), `pt_sync.py` (new),
`glb_check.py` and `shots.py` (new tests).

**In the lab:**
- The script is marked as the **pooltoy block** (`// POOLTOY BLOCK begin / end`), with a **host setting** at its top.
  On its own (no host) the lab runs exactly as before. Inside Mixmo the host gives the id prefix (`pt_`), whether the
  block runs its own frame loop, and where its classes go (on its own root instead of `<html>`).
- **"LAB ONLY" parts** inside the block: the rig matcher (Mixmo's own is the same code and is used there), the move
  buttons, pause and speed, the camera and "shake him", the divider, slider taps, Start fresh, Game mode, and the lit
  state of the move buttons. They stay in the lab; `pt_sync.py` leaves them out of Mixmo.
  (A change from the plan: Game mode and the controls stay in the lab as these parts, instead of moving out of the
  block. Same result, much less rewriting.)
- Two hooks connect them (`UI_HOOK`, `GAME_STEP`), so the block calls them only when they exist.
- The ids the block looks up by hand go through its own `$`; the CSS it needs in Mixmo (readout, the 3D message,
  the moves list) sits in one marked region; the panel (Look, Water, Deflate, Test moves, tuning) and the readout are
  marked in the page.
- The readout says "x 6 passes" (the handover's fix).

**`pt_sync.py`** writes three marked, generated parts into Mixmo: the CSS (scoped to `.ptroot`, ids prefixed `pt_`),
the markup (a `<template>` Mixmo clones when the pooltoy is first shown) and `function PT_make(HOST)`. Each part
carries a fingerprint of its own text: if one was edited by hand in Mixmo, it stops and changes nothing (`--force`
overwrites). `--check` says whether Mixmo has the lab's current block.

**Moved to later steps** (they can only be tested once Mixmo uses them): drawing with Mixmo's renderer, scene and
camera (M2); a body moved from outside (M4 for models, M4b for the side dancer).

**Checked:**
- The lab: `lab.py` 0 failures, the Test run identical to M0's (difference 0 over 417 pictures x 7 parts);
  `glb_check.py` 0 failures with both models, Test runs identical to M0's; `glb_tests.py` PASS normally and with the
  chat preview's limits faked; pictures (toy, Capsule at Flat 0.5) pixel-identical to M0's.
- The lab's own controls, live in the test browser: Walk, Spin, Test run, Pause, Game mode (W runs him), no errors.
- Mixmo with the block added: `full.py` 0 failures, goldens 470 / 944 unchanged, `rewind.py` 0 differ (both
  characters), 3D pictures pixel-identical to M0's.
- The block started inside Mixmo by hand (test only): the same amounts as the lab (toy 112.4 L, 45% = 50.6 L;
  Capsule 181.8 L), no errors, and Mixmo's own `game` class untouched.
- The only name the block takes from Mixmo is `mdlRig` (checked with a linter).
- `pt_sync.py`: run twice, the second run changes nothing; a hand edit in Mixmo's copy is caught.

## 10. M2 built (2026-11-14)

Files: `pooltoy-water-lab.html` (changed), `Mixmo.html` (changed, block synced).

**In the block (lab):**
- **A host's three.js.** Given Mixmo's three.js, renderer, scene and camera (`three`), the pooltoy is made as one group
  inside Mixmo's scene. It draws no ground or grid of its own (Mixmo's are there); its soft shadow stays. Mixmo sizes
  the view, places the camera and draws the picture; the pooltoy only updates its own parts just before.
- **Where he stands** (`place`): his middle's spot in Mixmo's scene, added to every point of him (and his shadow).
- **The loop split in two**, so Mixmo's loop can run it: `advance` (motion and water for one frame) and the picture.
  For a host: `tick(seconds)` and `draw()`, and `show(on)`.
- The GLB front-wall pass puts the camera's layers back exactly as they were (Mixmo's camera, not just layer 0).
- On its own the lab works exactly as before (same code paths; checked below).

**In Mixmo:**
- Its renderer gets a **stencil buffer** (the pooltoy's see-through skin needs it). Nothing else about it changes.
- **`PTH`**, the pooltoy's host: `ptMake()` makes the pooltoy the first time it's needed (after the 3D view has
  loaded), from the `<template>`; `ptShow(on)` shows or hides it; `PTH.place` says where he stands.
- Each frame while it's shown: its motion and water run in Mixmo's loop (`tick`), and it is drawn just before
  Mixmo's picture (`draw`). It counts as a change, so power saving's "keep the last picture" doesn't freeze the water.
- If the pooltoy's drawing ever fails, it is hidden and Mixmo carries on.
- Nothing shows it yet: the menu entry is M3, the model toggle M4.

**Checked:**
- The lab: `lab.py` 0 failures and its Test run identical to M0's; `glb_check.py` 0 failures with both models and
  identical Test runs; pictures pixel-identical.
- Mixmo with no pooltoy (stencil added): `full.py` 0 failures, goldens 470 / 944 unchanged, `rewind.py` 0 differ
  (both characters), 3D pictures pixel-identical to M0's.
- **In one picture** (test browser, Mixmo's camera, lights and ground): the regular sergal with the pooltoy toy
  beside him; the toy in front of him, the sergal seen through its skin; the Capsule at Flat 0.5; the Baller Fox loaded
  as a pooltoy (its textures in, 108.2 L, the same as in the lab), beside him and in front of him.
- **Live, in Mixmo's own loop:** the pooltoy runs, stops, its water sloshes (3.3 degrees just after a stop), the water
  stays at 50.58 L, and hiding it hides its group. No errors.

**Not yet:**
- The pooltoy doesn't travel through Mixmo's world when it walks (it walks on the spot, as in the lab's view). That
  comes with M3 (the camera follows him) and M4 / M4b (a body moved by Mixmo).
- Frame rate: the test browser draws in software, so its numbers mean nothing. Read on the iPhone once M3 puts him in
  the menu.

## 11. M3 built (2026-11-14)

Files: `Mixmo.html` (changed, block synced), `pooltoy-water-lab.html` (two small additions), `lab.py` (`--mixmo`),
`pt_mixmo.py` (new test).

**Pooltoy in the character menu.** Sergal (3 Legs), Sergal (regular), Robot, **Pooltoy**. Choosing him:
- he is drawn in Mixmo's scene (M2), his panel (Look, Water, Deflate, Test moves, tuning) takes the place of the
  character panels, in Mixmo's own style, and his numbers show in the view (Look > Numbers in the view);
- the title reads "The Pooltoy"; the Flip button shows (as for the Robot);
- **he moves himself**: the lab's own walking, turns, jumps and flips, which give the water its feel. Mixmo's controls
  tell him what to do, and **Mixmo follows him**: its position and heading are his every frame, so the camera, the
  ground grid and any models beside him go where he goes.

**The top bar:**
- **Animation menu:** Stand, Walk, Run (his speeds 0, 62, 175), **Jump** and **Drop (from high up)** (each plays once and
  the menu goes back to what he was doing), **Test run (pooltoy only)**: the lab's Test run, shown as "Test run:
  <move>" in the status line; when it ends the menu goes back to Stand.
- **Turn 90 left / right, 180:** his own turns. **Spin:** on; off winds down to the next quarter turn (as the lab's
  game does). He spins one way only (the lab's spin), whichever way the stick is circled.
- **Flip:** upside down and back, the lab's flip.
- **Pause** and **1x / 1/2 / 1/4:** stop him and slow him with everything else.
- **Game mode:** Mixmo's stick and keys, with the lab's steering (copied in): W runs, Shift or the arrow keys walk,
  a flick back turns him round at once (with a skid from a run), circling the stick spins him. The menu shows
  Stand / Walk / Run as he goes. A Test run plays on until the stick or keys are used.

**His own animations show him on his own:** while the Test run plays, any models beside him step out of the picture,
and come back when it ends (and for the other characters).

**Not for him yet, said in the page:** scrubbing and the step buttons are greyed out ("Rewinding isn't built for the
Pooltoy yet...", M7). With Renderer set to 2D the view says he is drawn in 3D only; back to 3D he is drawn again.

**Other:** Start fresh clears his saved settings too (`pwlab` keys). The speedometer (Dev) shows his speed.

**In the block (lab):** `testStart` / `testStop` (the lab's Test run button now uses them; same behaviour) and the
current test move's name, for Mixmo; one CSS line so his sliders lay out right in Mixmo's style (no change in the lab).

**Checked:**
- **The block inside Mixmo gives exactly the lab's numbers:** `lab.py --mixmo` 0 failures, and its Test run is identical
  to the lab's (difference 0 over 417 pictures x 7 parts).
- `pt_mixmo.py` (new, live in a test browser with three.js): 20 checks, 0 failures. Chosen: drawn, his panel and
  numbers, Flip shown, the sergal's panels hidden, scrubbing greyed out; his menu; Stand / Walk / Run; Mixmo follows
  him; turn, spin and its wind-down, flip and back, Jump once, Pause; the Test run from the menu and back to Stand;
  Game mode (W runs, a flick back on a run skids him round, letting go stops him); ten switches to the sergal and back
  with no errors; on the sergal the game keys move the sergal, not the hidden pooltoy; scrubbing back for the sergal;
  a model beside him hidden during his Test run and back after; the 2D renderer note.
- The lab: `lab.py` 0 failures, Test run identical to M0's; `glb_check.py` (fox) identical; pictures identical.
- Mixmo's own characters: `full.py` 0 failures, goldens 470 / 944 unchanged, `rewind.py` 0 differ, 3D pictures
  identical to M0's.

**Left for later:**
- **"Shake him"** (dragging him about) stays in the lab: in Mixmo a drag turns the camera.
- His GLB picker is still in his panel; M4 moves loading to Mixmo's model cards.
- **Frame rate on the iPhone:** not measurable here. Please read it in Mixmo with the Pooltoy (Test run), and with the
  fox as his body (Look > Choose a .glb file > GLB model).

Next: M4, GLB models as pooltoys (a toggle on each model card), or M4b, the pooltoy as a side dancer.

## 12. Handed over (2026-11-14)

This session stopped after M3 (user's call). Everything above passes on the files handed over. Next: M4 or M4b (user
to pick), then M5, M6, M7, B. The kept tests are in `mixmo-tests.zip`, folder `pooltoy/`. Neither artifact ("Mixmo",
"Pooltoy Water Lab") has been republished with the merge. The roadmap is now two files: `../roadmap.md` (what's next,
how things work) and `roadmap-done.md` (what was done).
