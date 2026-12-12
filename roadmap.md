# Roadmap

A procedural character and locomotion sandbox: build multi-limbed characters from parts, animate them
with procedural gaits, IK footstep planning and scrubbable multi-part transitions (morphs), and export
the results. Every motion comes from parameters, so the same settings always give the same result.

Long-term goals:

- A Mixamo-style tool: export skeletons and animations from the procedural system.
- A 3D JavaScript game built on the same engine.
- Import and export models as GLB and .blend.
  - GLB is the working format inside the app. A .blend file can only be read properly by Blender itself, so .blend
    files go through Blender (convert to GLB on the way in; open the GLB and save as .blend on the way out).
- Water physics inside transparent, rigged characters (pooltoy characters): water sloshes inside the body as it moves.
  - Going with faked slosh, drawn with the body as a mask: a world-level water surface, water shown only inside the
    body and below that surface. Springs tilt and wobble the surface; a fill slider sets the amount; the water line
    moves up or down so the amount stays the same when the body tilts. Flips pour the water to the lower end for free.
    No splashes; small extras (bubbles, a ripple on landing) can go on top. Best built once the renderer is three.js (Stage 4).
  - For rendering and export to Blender: real water particles. In the app, rendered frame by frame (not real time),
    the particles collide with a simple inside shape that follows the bones (capsules), and are drawn as one smooth
    water surface. For Blender, export the animated character plus that inside shape so Blender's own fluid
    simulation can fill it.
  - Output either as game-ready models and animations, or as rendered frames: frame by frame in the app, or in an
    external renderer such as Blender.
  - Refined 2026-11-12 in the Pooltoy Water Lab (user's idea): not one surface for the whole body, but the body and
    each limb as its own container with its own surface, and water passing between them through the joints (see the
    Pooltoys track, P1).

Constraint throughout: everything stays a single HTML file that runs on iPhone (Claude app preview and
w3schools) and on desktop browsers (mouse, trackpad and keyboard). Downloads only work from w3schools.

---

Contents: Plan at a glance; Part 1 Tracks (G, M, C, A, F, P); Part 2 Stages 0-9; Part 3 Rules and decisions;
Part 4 Handoff (files, tests, where code lives).

Split 2026-11-14 (user asked): this file is the roadmap, what's next and how things work. **What was done** (the
"Done" list and the dated log of finished work, formerly Part 4) is in `docs/roadmap-done.md`. When something is finished,
add a dated entry there and keep only its current state here.

---

## Plan at a glance (planner, updated 2026-12-07)

The one place to see what's done and what's next. Details live in the track sections below; keep this list in step
with them whenever something is finished or reordered.

How things are labelled (tidied 2026-11-09, because "step 2" meant four different things):
- Tracks (what's being built, Part 1): **G** Game, **M** Models (import), **C** Characters, **A** Animation soundboard,
  **F** Foot planting, **P** Pooltoys, **L** Looks. Items are numbered within their track: M2, C3, F5. The game's
  slices keep their letters: G-a to G-d.
- Stages (how the code is restructured, Part 2): always written "Stage 0" to "Stage 9". They are not steps of a track.
- Nothing else in this file uses bare numbers as names.

### Up next (in order)

1. [ ] **M4** Male sergal (no rig) fitted to the regular sergal's skeleton and weighted. (Models track)
2. [ ] **A1** Animation soundboard, robot flow. The game's action buttons will take over its job for the unusual
   animations. (Soundboard track) Its place before or after M4 is for the user to confirm.
3. [ ] **C2** Centaur: walk, gallop, idle, turns; the first character built mostly from shared pieces (Stage 2).
4. [ ] **C3** Sergal taur: horse or dog body; dragging his behind adds legs; walks like a horse, a dog or a centipede.

In progress / follow-ups:
- **Floats and pooltoy water** (2026-12-07; what was done is in `docs/roadmap-done.md`, "Floats, leaks, crumpling and the
  particle test"). Built: PF-1, PF-3a, PF-3b, PW-1. What's left, none of it started:
  - **PW-2** done 2026-12-07: the 40 fps was his inside picture (15 ms a frame); now 1.6 ms, 59 fps. Re-run the full test next.
  - **PW-3** Splashy (planned: `docs/pw3-splashy-plan.md`), **PW-4** Real with disappearing particles, **PW-5** the pond's water.
  - **PF-3c**, W1 to W8: pick up, toss, wear, dress, fold, shelve, torches. Starts with W1, dev mode. Waiting for go.
  - **PF-2** the pond, then rivers. **PF-3** spikes and popping; leaks on the first Pooltoy (W6 needs them).
  - Smaller: poke by tapping needs refining (user: later); the user's green dragon (he directs it); the drawer he expected
    to close by itself (no such code found; he hasn't said when it should close).
  The order above is from 2026-11-14; the user hasn't re-ordered it around these.
- **Pooltoy merge into Mixmo** (2026-11-14, user's decision): the Pooltoy Water Lab goes into Mixmo, the lab stays as
  the test bench. Plan and progress: `docs/mixmo-pooltoy-merge-plan.md`. Built: **M0** baselines, **M1** the pooltoy block
  (`pt_sync.py` copies it from the lab into Mixmo), **M2** drawn in Mixmo's own 3D scene, **M3** "Pooltoy" in the
  character menu, driven by Mixmo's top bar and Game mode. Next, in either order: **M4** a Normal / Pooltoy toggle on
  each imported model card (and the `blob:` texture fix for Mixmo's importer), **M4b** the tube pooltoy as a side
  dancer copying the regular sergal; then **M5** several pooltoys at once, **M6** kept tests / iPhone fps / publish,
  **M7** rewind for pooltoys; later **B** water as a 3D look on Mixmo's own characters (after P3-c). Rule from now on:
  the pooltoy block is edited only in the lab, then copied with `pt_sync.py`. To read on the user's iPhone: the frame
  rate with the Pooltoy character in Mixmo (Test run), and with the fox as his body.
- **Robot Ceiling** (2026-11-13, see "Robot Ceiling" in `docs/roadmap-done.md`): user's plan: gecko-style up (he jumps and whichever feet
  are nearest the ceiling grab it), two ways down (a cat-style drop, turning over in the air to land on his feet, and a
  swing down), and the ceiling only grabbable within his jumping reach. Stage 1 (no snaps) done and published; also
  done: the Dinosaur / Kangaroo drop onto all fours or all six, with or without a belly-down roll (user's request), and
  stage 2 (crouch, jump and grab; ceiling height and jump reach) and stage 3 (cat drop and swing down, every animation;
  float down stays as a third choice, user 2026-11-13); then the body / legs fix (hips stay on the body; lying runs turn
  end over end, or roll belly-up on a toggle); stage 4 (camera follows his height, Ceiling queue, turns wait during
  the move). Left of stage 4: the user's phone check.
- **Robot Flip** (2026-11-13, see "Robot Flip: old Over (slow) / front handspring (fast)" in `docs/roadmap-done.md`): the Over button is
  now **Flip**, taps queue, and a speedometer picks the move: slow = the old Over (unchanged), fast or lying =
  a new front handspring that lands on the other end and stays in the same animation. Stages 0-D done and published;
  stage E (3D renderer and creature skins on the hands, imported models, phone performance) still to do. Golden
  frames, full.py, rewind.py, regress.py and the rise checks all pass (full.py's one expectation updated).
- **P1** Pooltoy water: built as its own lab, "Pooltoy Water Lab" (2026-11-11 / 12); since 2026-11-14 it is also in
  Mixmo as the Pooltoy character (merge M3, above). Not done: the water as a "3D look" on Mixmo's own characters
  (merge step B), water particles for rendering and Blender export. Details: Pooltoys track (P1),
  `docs/pooltoy-water-research.md`, `docs/mixmo-pooltoy-merge-plan.md`.
- **M3** done 2026-11-11 (first version): Body preset Sergal / Fox on the regular sergal, with per-preset leg lengths.
  To review on the user's side: does the fox's run look lighter now? Not done: M2 tuning item 3 (hip roll and
  shoulder counter-twist), a plantigrade preset for fox_015, run on all fours.
- **M2** done 2026-11-09 (first version): imported models copy the regular sergal's moves. Parked by the user: run
  on all fours (the Female sergal should get it first, the fox later).
- **C1** Regular sergal (first version done 2026-11-09): still to do, the pull-apart hands over to him (each half after
  the split is exactly this character) and his own look (today he is the merged sergal's parts on two hips).

### Later (not ordered yet)

- [ ] **G-d** Game, shelved by the user (2026-11-08); order when resumed: seeded generated terrain, then pits, rivers
  (own simple water), crocodiles, flail / swim / dive animations; after rivers, the ceiling (tap to stick, a way down).
  Then Stage 9 (three.js game prototype).
- [ ] **F1-F5** Foot planting modes (agreed 2026-11-08): Off / Height only / Full plant, stride matched to speed, plant
  strength, plant only when slow, foot-slide readout.
- [ ] **L1** Fur: shell layers as a "3D look" option, a material that works on any body (parked 2026-11-08). With tubes
  built once, a shell is the same tube segments drawn again a little fatter and see-through, so it's cheap to add.
- [ ] **L2** Realistic (still cartoony) sergal with realistic hair: waiting for the go-ahead; L1 is the first step,
  the full look needs a sculpted body (Stage 7).
- [ ] **P1** (the rest; the lab is done and in Mixmo as a character, see above) the water as a "3D look" option on
  Mixmo's own characters (merge step B); lab ideas not built (the stream through a joint, smoothing the
  step at joints, splitting long limbs at elbow and knee); water particles for rendering and Blender export.
- [ ] **P2** Pooltoy characters: ring and no-ring pooltoys, inflating (garden hose, belly-button valve), deflated,
  packed into a box or bag. Deflating has a build plan, `pooltoy-deflate-plan.md` (steps P2-0 to P2-k, and P2-w);
  P2-0 and P2-a are built (2026-11-12), P2-b (one part flattens) 2026-11-13. Then the GLB trial P3-0 (user's choice,
  built the same day). Next: P2-c (built in the lab, then copied into Mixmo with `pt_sync.py`). Still welcome: the iPhone frame rate with Flat and with the GLB model. See the Pooltoys track.
- [ ] **P2-w** (shelved by the user, 2026-11-13; the lab stays on WebGL) WebGPU where the browser has it (the PC / Mac testing side), WebGL as the fallback, and a switch to
  run WebGL on a PC (user, 2026-11-13). three.js's WebGPU renderer needs every custom shader rewritten in TSL, so it
  starts with a short trial in the lab (P2-w0). Mixmo follows later. See the Pooltoys track and Stage 4.
- [x] **P3-0** GLB trial built 2026-11-13: Look > Choose a .glb file, Body > GLB model. The Baller Fox (or the
  Female sergal) stands in the lab with see-through textured skin and the water inside her, drawn with her own mesh;
  a hidden inside shape fitted to her bones runs the lab's water maths unchanged (7 containers, joints, waves,
  Flat). Statue for now. To read on the iPhone: the frame rate (5 passes of 70,000 triangles). Then decide where
  P2-c to P2-h are built. Details: `pooltoy-deflate-plan.md`, section 8.
  Fix 2026-11-13 (user's iPhone): textures failed in the Claude app ("Couldn't load texture blob-request://...":
  the app blocks `blob:` addresses); the lab now hands the reader each picture as a `data:` address. Mixmo's GLB
  importer has the same problem in the Claude app and needs the same fix. Also "Numbers in the view: FPS only".
  Later the same night (user): Water opacity slider; Remove the model; fix: from above, a model's water was drawn
  on top of its skin (full parts' surfaces floated in front of it); now checked against the hidden inside shape.
- [x] **PF-1** Floats (2026-12-07): `pooltoy` merged into main. Unicorn and flamingo swim rings with plesiosaur flippers,
  flat blinking eyes (one sheet, texture coordinates move), sea lion push and glide, Floor: Smooth / Grass / Rocks.
  Code: `buildFloat`, `floatDrive`, `floatGround`, `eyeTick`, `eyeSheet` in the lab's block. Test: `tests/pooltoy/floats.py`.
- [ ] **PF-2** The pond (then rivers): port Web Ocean's wave maths (MIT) to WebGL, calm; the floats are fastest on water.
- [ ] **PW** A second water sim (user, 2026-12-07): Water: Now / Splashy / Real. See "PW: a second water sim" in the Pooltoys track.
  PW-1, the iPhone particle test, is built and run: about 25,000 particles at 30 fps. Next PW-2.
- [x] **PF-3a** Leaks and spillage on the floats (2026-12-07): Firmness slider, overfill (swell, shine, seam hiss), holes of
  three sizes (tap to poke), valve, streams, puffs, puddles, going weak, limp and flat, Patch and refill; Carpet floor (the
  default). Off by default: leaks push him, sounds. Code: `leakStep`, `pokeRay`, `spillStep`, `leakDraw`; test:
  `tests/pooltoy/leaks.py`. Not yet: the first Pooltoy; spikes and popping (PF-3).
- [ ] **PF-3c** Pick up, toss, wear, dress, fold and shelve a pooltoy in any state (user, 2026-12-07), including pooltoys
  wearing pooltoys, and the shrinking / growth torches. Planned, not built: steps W1 to W8 in "PF-3c: Wearing and
  handling pooltoys" in the Pooltoys track.
- [x] **PF-3b** The crumpled pile (2026-12-07): empty, a cloth sheet cut from his own outline crumples into a pile; Crumpled /
  Laid flat; God mode (the pile wriggles, inches along, spins). Printed eyes show through from behind. Code: `crBake`, `crStep`, `crDraw`.
- [x] **PF-3c** Softer hand-over to the pile (2026-12-08): a "Flattest when empty" slider and a 2.2 s fade. Replaced by
  PF-3d the same day (user: the fade exposed the swap; he should stay stretched and flat with wrinkles showing).
- [x] **PF-3d** Empty, he stays himself (user, 2026-12-08). "When empty: Stays himself / Becomes the pile" (`S.empty`,
  default self): no cloth sheet takes over; he lies flat ("Flattest when empty", `S.flat0`, default 0.91, user 2026-12-08).
  **Painted wrinkles** on his own skin (`WRK_GLSL` in `SKIN_FS`): crumple lines all over and puckers along the flat rim,
  a pattern fixed to his body coordinates (`uBI`, `uBO`), strength `uWr` from "Wrinkles start at" (`S.wrAt`, 0.4) down
  to empty, "Wrinkles" slider (`S.wrk`). Off (uWr 0) the picture is exactly as before. The pile and its fade are
  unchanged behind "Becomes the pile" (fade back to 0.9 s).
- [ ] **PF-3e** Real creases (user, 2026-12-08: painted first, then real): the outline itself crinkles (vertex bumps).
- [ ] **PF-3f** Crumpling when other characters toss and turn him (user, 2026-12-08), by folding his own body, not by
  swapping in the sheet. Needs characters to interact with him first.
- Known, older than PF-3c: `pt_mixmo.py` fails "2D renderer: a note in the view; back to 3D he's drawn again" on the
  build before 2026-12-08 too.
- [ ] **PF-3** Leaks and popping. Decided (user, 2026-12-07; replaces older notes where they differ):
  - All pooltoys are alive. Only sharp things (spikes, being popped) burst them; never falls or rough ground.
  - Overfilled: swells, highlights shine on the glossy skin, then a seam hisses as a warning.
  - Losing air or water (his "blood"): weaker and droopier but awake and fighting it, not sleepy.
  - Empty: a limp pile. God mode: the pile has its own wriggling animation.
  - Water with no air: exactly as strong as air; popped, water comes out instead of a balloon's air.
- [ ] **P2-c** staged plan (2026-11-13, user: Press him last): c1 air of his own and pressure; c2 flatness solved
  per part (per-tube directions on the toy); c3 valves and leaks; c4 the stream and the puddle; c5 readout, tests,
  iPhone; c6 Press him. Four decisions for the user (sealed pouring, Press all test slider, puddle, GLB valve spots).
  See `pooltoy-deflate-plan.md`, P2-c.
- [ ] **P3** Textured and imported (GLB) pooltoys: P3-0 built (above); the rest is planned in `pooltoy-glb-plan.md`
  (P3-a inside shape measured from the mesh, P3-b water drawing cleanup, P3-c bones move, P3-m print mask and model
  rules, P3-d into Mixmo, now mostly merge step M4, P3-e export). Five questions for the user are open there.
- [ ] **Texture painter** (user, 2026-11-14): a separate app first. Paints a model's texture, and could paint the
  pooltoy's print mask (clear vinyl against printed ink, P3-m). Models pass to and from Mixmo as GLB.
- [ ] **Sculptor** for our own models (user, 2026-11-14): a separate app first, for fine-tuning the built-in
  characters' shapes, such as the sergal's body. Needs a mesh version of their body first (Stage 7's sculpted bodies,
  L2). The user's ZBrush-style sculpting app is a possible start.
- [ ] **C3 body types** (idea, 2026-11-11): horse, dog or big cat lower body, gaits and speeds worked out from leg
  length and weight; dog trot / pace, double-suspension gallop; a speedometer and rear up (inspired by typescript.dev's
  procedural horse). See "C3 body types" in the Characters track.
- [ ] **C** ideas: gecko skeleton (walls and ceilings); colour-coded sergals; new creatures (snake, spider, bird,
  flying bird, bird humans, spider queen, mermaids).
- [ ] **MLT** Melting (idea, user 2026-12-12): characters melt like ice cream on a hot day - sag, drip, pool into a
  puddle. **Pooltoys don't melt** (user): vinyl deflates instead (P2), so pooltoy materials are left out and a pooltoy
  under "Melt" does nothing (or deflates). What it takes, as of today: Mixmo has one `onBeforeCompile` and its own
  `ShaderMaterial`s, so (1) a shared melt chunk with `uMelt` 0..1: after skinning, drop each vertex by
  `uMelt * height above floor`, clamp at the floor and spread outward near it (keeps volume, the same idea as the
  deflate research: flatter and wider, not smaller), noise for lumpy sagging, thin parts (ears, tail, toes) first;
  (2) put it on every non-pooltoy material: the procedural sergal tubes, the robot and its creature skins, imported GLB
  `SkinnedMesh`es (patch their materials on import, M1), plus their depth / shadow materials so shadows melt too;
  (3) wet look (lower roughness as it melts); (4) capped instanced drips; the agent makes a first pass of drip start points (low-facing spots like chin, belly), then the user picks where drips start (user, 2026-12-12): a Melt edit mode to tap-add / remove / drag points, stored as bone + local offset per character and saved with it; and a
  growing glossy puddle disc; (5) walk cycles keep running and the shader drags them down, so melting while walking
  comes free; (6) a Melt slider first, then a soundboard move (A track); golden-frame tests with `uMelt = 0` must not
  change. Easier after Stage 4 (renderer as a swappable layer), where one material list per character exists. The
  horse repo has the same idea (docs/horse-roadmap.md, "Melting"); share the chunk when the horse comes into Mixmo.
- [ ] Editable morphs: sliders for timing, height, lean, part lengths.
- [ ] Animation soundboard rules written by the user (after A1).
- [ ] Stages: finish Stage 2; Stage 3 (engine separate from the editor); Stage 5 (editor built from the character
  definition); Stage 6 (export GLB with skeleton and animation clips); Stage 7 (import and retarget, sculpted bodies;
  M2-M4 are its first pieces); GLB / .blend export.

### Known issues

Bugs to fix next session (written 2026-11-11, both in the robot's Over). Update 2026-11-13: with the Flip button both
now only happen if the speedometer threshold is set above the Kangaroo's speed (150) or the lying runs' (~190); at the
default (100) the Kangaroo and every lying run play the handspring instead, which has neither problem.
- [ ] **Kangaroo hop, Over: the body drops in one frame.** Robot, Kangaroo hop, press Over: on the status line's
  frames 13 -> 14 of 26 of "Over: dropping onto all six" (half way through the switch) the whole body drops about 47
  units in a single frame, and a frame or two later (frame 15) one joint dips about 9 below the ground. The user saw
  it too. It is new with the planted drop: the file from before it has no such jump (an earlier note here said it was
  there before, about 38; that was wrong, the 38 was a single limb moving).
  - Cause (worked out, not yet fixed): the propped tail stops being a prop when `tailCurve` blends below 0.5, exactly
    at that frame. As a prop it may reach 1.6x a leg's length; as a leg it gets the normal reach, but the planted drop
    is still holding it on the prop's spot far behind him (`T.A`, held until 55% of the drop), so `reachLimit` crouches
    the whole body at once to reach it.
  - Fix to try: have the tail finish its step in under his hips before `tailCurve` reaches 0.5 (window about 0.15-0.45
    in place of 0.55-0.92 in `DP.T`), or keep the wider reach (or give the limb slack in `lims`) until its step is
    done. Then check the joint that dips at frame 15 is gone.
  - How to see it: `python3 t/roo.py http://localhost:8765/Mixmo.html` (in mixmo-tests.zip) prints the frames where the
    body moves more than 12 or a joint goes under 2; it should print nothing once fixed. `t/drop2.py` shows it as
    "roo ... biggest move/frame 49.7, lowest joint -8.9".
- [ ] **Over from a lying run still runs the six-leg gait.** Robot in Run on five (either tail up), Run on four or the
  dog run, press Over: the planted drop is skipped (it is only used from upright animations), so he switches to Run on
  all six and keeps running, every leg stepping, right into the rise; the red paws lift again by about 16 and the
  rise has to catch moving paws. From Run on all six itself there is no drop at all and the rise starts from the
  gallop (the red paws move up to 16 in its first half second).
  - To do: a planted version for a robot that is already lying: coast to a stop, limbs that are up (a raised tail or
    head end) come down onto their spots, paws on the ground stay or take one step, then the rise. The pieces exist
    (`WALKOVER.pd`, `dropPlan`, `restAt`); `$("tF").onclick` refuses it today with `!LYING.has(mode)`, and from Run on
    all six there is no switch to tie the coast to (`DROP_G` runs on `blendU`), so that case needs its own short timer.
  - How to see it: `t/drop2.py` lines "run5b" and "run6" ("planted drop False").

Other known issues:
- [ ] GLB textures in the Claude app (found in the Pooltoy Water Lab, 2026-11-13): the app blocks `blob:` addresses
  ("Couldn't load texture blob-request://..."), so Mixmo's GLB importer can't show a model's textures there. The lab's
  fix (`glbImages`): decode each picture straight from its bytes with `createImageBitmap` (fetching a `data:` address
  fails too, see `glb-texture-compat.md`). Mixmo's importer gets it in merge step M4. (A pooltoy's own GLB picker in
  Mixmo already has the fix, being the lab's code.)
- [ ] Robot Walk on three: one 10-unit hip-turn step left (its swap happens while the paw is planted).
- [ ] Robot planted paw blocks sink about 2 units at the corners. (The handspring plants its hands at 4.4 instead of 3.2 to avoid it; the gait and the old Over still sink.)
- [ ] Head-up 4/5-leg runs, "Swap ends": the head is hidden after the swap (temporary; user will look into it).
- [ ] Golden frames don't cover "Idle, third leg as a tail" or the regular sergal yet.
- [ ] Planted paws slide during turns (about 1 unit per frame at worst, 90° buttons and game steering alike) and up
  to about 1.7 mid-switch between animations; full.py doesn't test turns or switches (found 2026-11-08, see "Three ways
  to use the app"). The foot-slide readout F5 (Foot planting track) would show it live.
- [ ] Planted rise, small things: the last paw steps onto the walking footprints slide up to 0.4-0.9 a frame for a few
  frames (the footprints themselves shift while his travel fades back in); on hills an arm passing close to a hilltop
  can jump once (the floor guard works in 2° steps). The turn buttons and Spin do nothing during the 1.4 s of the rise
  (a 180 with a skid pulled him off his planted paws); they work again as soon as he is up.
- [ ] The gripping rise (from the other 2026-11-11 session: red paws hold the ground and step in towards the middle,
  so they end up in a line) is still used when he rises from all six into another lying run, while reversed, on the
  ceiling, while spinning or in the middle of a turn. The planted rise covers every other case.


---

# Part 1: Tracks (what is being built, by topic)

## Game track (G): Three ways to use the app (user's plan, 2026-11-08)

Blockers check (2026-11-08): none. The engine already has a target heading and turn rate (`HEAD_T`, `OMEGA`) that
footstep planning uses (`predictFoot`), so free steering builds on what the 90° turns use. Keys: only Space is taken
(play / pause); WASD, the arrows and Shift are free. Things to watch: planted paws must not slide during free
steering (full.py's slide check); key presses while rewound must branch the history like clicks do; the 90° snapping
is for the turn buttons only (free steering faces any direction); joystick "up" should mean away from the camera.

- Game (the mini game; called "Simple player" at first): drive the character with a joystick instead of the turn buttons and the
  animation menu. Push the stick to walk that way, all the way to run; Ctrl and Shift change the sprint speed
  (keyboard). Generated terrain to roam.
- Animation player: today's player mode (animation menu, turn buttons, timeline and rewind, looks, terrain, power
  saving).
- Dev: today's Dev mode (everything else).
- Fits Stage 8 (game controls: speed and direction pick the gait, actions fire morphs) and Stage 9 (terrain, the
  first playable piece).
- G-a, done 2026-11-08:
  - "Mode: Game / Animation player / Dev" replaces the Dev on/off switch (remembered as `mixmoTier`; an old Dev "on"
    becomes Dev). "Advanced player" renamed "Animation player" (the Mixmo idea). Game hides the animation menu, turn
    buttons, timeline and status line (class `anim`), shows a controls tip (`#gameTip`), and keeps playing.
  - `gameInput` / `gameStep`: WASD = Run; with Shift = Walk; arrows = Walk; nothing pressed = Idle (mode switched via
    the animation menu's own code, so blends work as usual). Direction as seen from the camera (W away, D right; checked
    for both characters). Keys pressed while rewound branch the history. Ctrl / Cmd / Alt combos are ignored.
  - Turning: the turn rate eases in and out (at most 7 rad/s², up to 3.0 rad/s running / 2.2 walking, slowing as he
    nears the new direction). A sudden rate change made planted paws jump up to 13 units, because the footstep
    planner assumes the rate changes smoothly.
- Fix (user's screenshots): switching Mode left the view's picture at its old size (squashed or stretched) until the
  divider was dragged, because the view only resized on a window resize or a divider drag. Now the view watches its
  own size (ResizeObserver on the canvas) and resizes whenever it changes, whatever the cause.
- Known issue found on the way: in live playback, planted paws slide during turns. The worst single-frame slide is
  about 1 unit, both for the existing 90° buttons and for game steering. Mode switches from the menu slide up to about
  1.7 mid-blend. full.py only checks straight lines and spins after a switch has finished, so it never saw this.
  Worth a turning and blending slide check, then a fix.
- G-b, reworked 2026-11-08 (user's design): the round show/hide button is replaced by a touch control area, a
  translucent box over the left half of the view saying "Tap and drag here to move." Touching anywhere in it puts a
  joystick under the thumb (`#stickZone`, floating `#stick`). The box's tint and label disappear after the first
  touch (the area keeps working) and come back when the page is reloaded (not remembered). Shown in Game on the
  touch layout only; on the desktop layout the mouse orbits everywhere and the keys steer. The right half still
  orbits / zooms the camera. Tested: run at full push, walk at a small one, idle on release, camera unmoved by the
  stick, right-half drag turns the camera, label back after reload.
- Spin gesture made forgiving (user: thumb circles don't reach the edge, 2026-11-08): counts from 30% out (was 60%),
  and a dip towards the centre under 0.4 s keeps the count instead of starting over. Tested: small even, small wobbly
  and big wobbly circles all start the spin after 1.5-2 turns; tiny circles near the centre and steering back and
  forth don't.
- Reversal (user's report, 2026-11-08): flicking the stick (or the keys) to the opposite direction while walking or
  running now plays the 180 turn towards the new direction, with the skid when running fast, instead of steering
  round in a curve. "Flick" = the input pointed more than ~140° away within the last 0.3 s (`GHIST`), he faces more
  than ~115° away from it, and he's moving (walk / run, travel 40+). Setting off from standing or sweeping the stick
  slowly round still just steers. `startTurn(kind, exact)` turns by the exact angle for the game (the turn buttons
  still square up to a main direction). Tested both characters: run flick → skid 180, walk flick → 180 (178-179°),
  W then S → skid 180; set-off and slow sweep → no turn animation.
- Robot forms (user's idea, 2026-11-08): his other animations become choices in the game. Panel "Robot forms" under
  the view (Game, robot only; remembered, `mixmoForms`):
  - Walk: on three / on two, tail up. Between (an in-between speed): Off / Dinosaur / Kangaroo hop. Run: any of the
    eight runs (upright, tail up, dog, on four, the three five-leg runs, all six).
  - Joystick zones: under 50% walk, 50-82% the in-between form, 82%+ run. Keys: WASD run, Shift / arrows walk, Ctrl
    = the in-between form (user's choice). Ctrl+A / S / D are blocked from selecting / saving / bookmarking; Ctrl+W
    closes the tab on Windows and pages can't stop it (fine on a Mac), so the tip suggests Ctrl with the arrows.
  - T-pose is an emote: a "T-pose" action button in the view while he stands still (`EMOTE`); tap again or move to end.
  - Steering follows the way he actually travels: in a lying run that has swapped ends he travels backwards, so a
    flick back swaps ends and he heads off the new way. The flick 180 now works in any moving form.
  - Tested: zones give walk / dino / run; Kangaroo, walk on two and all six apply; all-six flick swaps ends and he
    travels toward the new direction; T-pose plays and ends on moving; Ctrl + arrow and Ctrl + D give the in-between
    form with no bookmark dialog; the panel and button hide for the sergal.
- Fix (user's screenshots, iPhone): the Robot forms panel and the long game tip sat in the top pane with the view, so
  opening the panel squeezed the view to nothing, and three.js then failed on the zero-sized view ("Script error." in
  the console: errors from a script loaded off another site are hidden that way). Both now sit at the top of the
  editor (bottom pane); the view keeps the top pane. Also, nothing is drawn while the view is under 8 px either way.
- Fix (user's report, 2026-11-09): after a 180 turn with the keys he jogged a bit before stopping. The game froze his
  speed while a turn played, so letting go mid-turn only took effect afterwards (he left the turn at travel 175 and
  drifted 54 units). Now his speed follows the input during a 180 turn too (steering still waits for the turn to end;
  during a Spin speed stays frozen, as the stick is out while circling). Tested: let go mid-turn -> standing still
  when it ends; holding S -> runs off the new way; a running reversal still skids.
- Game now also shows the status line (LOOP / MORPH, animation or morph part, frame) as debug info, and the timeline:
  Pause / Play, step back / forward and the scrubber (user, 2026-11-09). While the scrubber is being dragged the game
  controls are ignored (keys, joystick, steering), so the scrubber wins; after letting go, a key or the stick carries
  on from that moment (cuts the history there, like any change while rewound). Tested: W pressed mid-drag stays
  rewound; after release W goes live and runs.
- Left / right arrow keys = the step buttons (user, 2026-11-09). Animation player and Dev: always. Game: only while
  paused or rewound (playing, the arrows walk); WASD or Space carry on. A focused slider or menu keeps its own arrow
  keys (the scrubber excepted). Button tooltips and the game tip mention it. Tested in all three modes.
- G-b, first version (replaced):
  - A round button in the bottom-left of the view (Game only) shows / hides the joystick (remembered, `mixmoStick`);
    the game tip says it's there. Push a little = Walk, all the way (80%+) = Run, centre / let go = Idle; up = away
    from the camera, like the keys. The stick wins over the keys while held. Its touches never reach the view (no
    orbit, reset or hold flash), so a second finger can still orbit / zoom the camera.
  - Secret Spin: circle the stick about one and a half turns (pushed well out) to start a Spin; it keeps spinning while
    you keep circling, and winds down to a main direction once you stop or let go (`stickSpinStep`). The tip hints:
    "Psst: try spinning the joystick round."
  - Tested with pointer drags: walk / run / idle by push distance, camera unmoved, spin starts, keeps going while
    circling, ends square on.
- Decided (user, 2026-11-08):
  - Phones: an on-screen joystick, hidden by default; a tip tells the player it's there.
  - Desktop: both WASD and the arrow keys. WASD on their own = sprint. Shift = slow down (WASD + Shift = walking
    speed). The arrow keys are simply walking speed, i.e. the same as WASD + Shift (a little troll for players).
    Ctrl does nothing.
  - Spin: spin the joystick round (a "secret" move, like some games have).
  - Ceiling: when he's under a ceiling, tap (or click) the ceiling to make him stick to it; on desktop a tip says so.
    Getting back down on a phone: open question (ideas: tap the floor under him; a "Drop" button that only appears
    while he's on the ceiling; pull the joystick down hard).
  - Terrain ideas for ceilings (user, 2026-11-08): pits, rivers, or rivers with crocodiles under a ceiling, so he can't
    come down there and has to cross along the ceiling. Dropping over a hazard is allowed: he falls in, for a splash
    or a crocodile chase (user liked this, 2026-11-08).
  - River water: its own simpler water system, separate from the pooltoy water (user, 2026-11-08). The pooltoy water
    sloshes inside a body; a river only needs a moving surface, a splash and maybe swimming, so it can stay simple.
  - New animations this needs (user, 2026-11-08), for each character: flailing (falling, or in trouble in the water),
    swimming, and a dive (when the water below has no hazard in it, he dives in instead of falling).
  - The game's action buttons will cover the soundboard's job for the more unusual animations (an action button per
    unusual animation, offered when it fits).
  - Terrain: generated from a seed (the same seed gives the same world). Camera controls: the same as today.
  - More to come from the user.

## Models track (M): importing the user's models

One biped-with-a-tail character with presets, sergal and fox (user, 2026-11-09). In order:
- **M1** GLB importer: load a GLB, show it, read its rig; Baller Fox and Female sergal presets. Done 2026-11-09.
- **M2** The model walks with the app's gaits (the regular sergal's pose drives the mapped bones). Done 2026-11-09.
- **M3** A fox preset made from the Baller Fox's bone lengths (needs per-character leg lengths). Done 2026-11-11.
- **M4** The Male sergal (no rig) fitted to the sergal skeleton and weighted (Stage 7 non-rigged path).
Clothes come later as outfits (body-only first); cheap cloth = spring bones.

### M1: GLB importer (done 2026-11-09)

- User's choice: show the model first, walking later. Presets: Baller Fox (one preset), Female sergal (the second).
- Editor panel "Import a model (.glb)" (Animation player and Dev): choose a .glb (Files on a phone; nothing is uploaded,
  gone on reload). Loading three.js and the GLB reader happens on demand; in 2D the panel offers "Switch to 3D".
  Errors are shown in the panel (offline, a .gltf with separate files, a broken file); the rest of the app keeps going.
- Shown in the 3D view: "Beside him" (fixed in the world, 120 units to his right, facing his way) or "In his place"
  (stands where he is, turns with him, and he is hidden); scaled so its height matches his (156, ears included), with a
  size slider (25-200%); "Bones: Shown" draws the skeleton on top. "Remove" frees it.
- Info: file size, meshes, triangles, materials, textures, bones, face / shape keys, animations, height in file units;
  the rig: which preset it matched (or "guessed"), a part -> bone table (hips, spine, chest, neck, head, legs with
  toes, arms, tail chain), left-leg proportions as % of hip height (compare with his: hip 78, thigh 30, shin 30, foot
  22), the preset's notes, and the full bone tree.
- Bone names compared loosely (`boneKey`): Blender's glTF suffixes ("_090_98"), case, spaces and the characters
  three.js strips from names are ignored. Presets (`MPRESETS`) need a few key bones to match: Baller Fox (hips,
  headbone, thighl, shinl, footl, tailroot, lowerchest), Female sergal (hips, llegupper, lleglower, lfoot, ltoes,
  tail1, tailend, chest), fox_015 (hips, spine, thigh / shin / foot). Other rigs: `mdlGuess` (Blender, Mixamo,
  VRM-style names, prefixes like "mixamorig" stripped). Tested with made-up GLBs: a Baller-Fox-named rig (preset found,
  all parts), a Mixamo rig (all 15 parts guessed), a mesh without bones.
- Rigs read from the user's Blender files (2026-11-09):
  - Baller Fox: 111 bones. Hips -> spine -> Lowerchest -> upper chest -> neck -> HeadBone (jaw, eyes, ears 2 x 4, hair
    17, face fluff); shoulder / upper_arm / forearm / hand with fingers; thigh / shin / foot; TailRoot + tail1-10;
    breast and butt bones. Legs: hip 1.22 m, knee 0.73, ankle 0.06 (thigh 0.51, shin 0.71). T-pose.
  - Female sergal: 107 bones, in centimetres. Hips -> Spine -> Chest -> Neck -> Head (ears, hair chains); l/r
    Shoulder, ArmUpper, ArmLower, Hand with fingers; l/r LegUpper (hip 110), LegLower (knee 62), Foot (ankle 3.8),
    Toes; Tail1, Tail2, Tail2.001-.004, TailEnd. T-pose. 19 face shapes.
  - fox_015: Hips, Spine, thigh / shin / foot L / R (8 bones).
- GLB files exported for the user (2026-11-09, with the settings above, no animation): `fox\fox_015.glb` (11 MB:
  body, rig, eyes), `sergal\Female\female_sergal_body.glb` (26 MB: body, hair, jewels, no shirt / shorts / dress),
  `Baller Fox\baller_fox_body.glb` (8 MB: body, face, ears / tail; no socks or sweater dress). They couldn't be copied
  into the session (folder access was declined), so the real files are untested here.
- Fix 2026-11-09 (user's screenshots: the Female sergal lay on her back, tail hanging into the floor): her Blender rig's
  rest pose lies down and her standing pose is a pose (Hips turned 90°; the armature object is turned -90° and scaled
  100). Exported with "Use Rest Position" on, the GLB got the lying rest pose.
  Re-exported with it off (same file); the GLB's hips are now turned upright. The Baller Fox's export was already
  upright. The app now warns when a recognised model lies down (hips-to-head not pointing up) and says to export with
  "Use Rest Position" off.
- Fix: the bone overlay fanned out lines from the feet: Blender's glTF importer leaves zero-size "..._end" tip bones,
  which here sit at the origin. The overlay is now the app's own lines (bone to parent), skipping "_end" bones.
- The importer also shows in Game (user, 2026-11-09): choose / remove, where, size and the lying-down warning; the
  technical details (bones switch, counts, rig table, proportions, bone list) are for Animation player and Dev.
- Tested with the user's real files (attached to the chat, 2026-11-09): Baller Fox (111 bones, 70k triangles, preset
  found, textured: orange / white / black) and Female sergal (107 bones, 64k triangles, preset found, upright after
  the re-export). The Female's textures do load; her body texture is a plain mid-grey with dark claws (same in
  Blender's material preview), so she looks untextured.
- Fix (user: "when they turn 180 they turn round a point behind the legs"): models were centred on their bounding
  box, which the tail pulls back about 40 units. Now the turning point is between the feet (ankles and toes), or
  under the hips, or the box centre without a rig. Checked: both feet now sit either side of the turning point.
- Fix (user's iPhone screenshot, 2026-11-09): the iOS file picker greyed out .glb files (iOS has no file type for
  .glb, so the picker's filter matched nothing). On iPhone / iPad the filter is dropped and every file can be picked;
  the app then checks the file starts with "glTF" (or is a .gltf text file) and otherwise says it isn't a GLB.
  Desktop keeps the .glb / .gltf filter. Tested with an emulated iPhone 13: a .txt is refused with that message, the
  Baller Fox GLB loads.
- No haptic tick on "Choose a .glb file" (user, 2026-11-09): it opens the system file picker, which gives its own
  feedback. Any button can opt out of the tick with `data-nohaptic`.
- three.js now loads from jsDelivr's ESM build (`three@0.170.0/+esm`) so the GLB reader (`GLTFLoader.js/+esm`) shares
  the same copy of three.
- M2 plan (as written before it was built): drive the mapped bones from the regular sergal's pose: hips position and turn, spine lean, thigh /
  shin / foot angles (the rig's rest pose as the zero), arms from T-pose down to his arm angles, tail chain, head.
  Leg lengths differ, so feet are placed by IK on the model's own leg lengths. Then the presets' proportions feed the
  regular sergal (per-character leg lengths).

### M2: models copy his moves (done 2026-11-09)

- User's choices: a switch between a statue and copying his moves, both in his place and beside him ("dance
  partner"); run on all fours parked (Female sergal first, the fox later).
- Panel: "Pose: Statue / Copies his moves" (all tiers). Copies his moves needs the regular sergal; picking it switches
  to him, and with another character the model stands as a statue and the panel says why. While it moves the size
  slider is off: the model is sized so its hips are as high as his (that keeps the footprints the right size for its
  legs, so planted feet don't slide).
- How: the regular sergal's builder records his skeleton each frame (`REC`: body frame, each leg's hip / knee / hock /
  paw / toe, arms, neck and head frame, tail points; turned to his heading). `mdlDrive` then, from the model's rest
  pose each frame: hips take half his torso's turn and lean (spine 75%, chest all of it) and move so the thigh heads
  sit on his hip joints; if a footprint is out of reach the hips lower until it fits (as he crouches); each leg is a
  two-bone solve on the model's own thigh and shin lengths, ankle placed over his paw at the model's own ankle height
  (minus the toes' reach for the Female sergal), knee bent towards his knee; feet stay level, turned his way; upper
  arms and forearms point the way his do (out of the T-pose); the neck points along his neck and the head copies his
  head's turn and nod; his tail curve is laid along the model's tail bones by length. Set up once per model
  (`mdlMotionSetup`: rest pose, which way each bone points, leg lengths, ankle heights, tail fractions).
- Checked with the user's files: planted feet sit at the model's own ankle height (Baller Fox 3.9, Female sergal 3.0)
  and slide at most 0.05 in idle, walk and run (the app's own limit); before the hip-lowering the run slid 0.33.
  Screenshots: idle, walk, run from the side and three-quarter, dance partner walking and turning, spin in place,
  game run with W. Her head is tipped 3° from her statue pose, which is just how she's modelled.
- Known limits: the dance partner swings round him when he turns (its feet slide in turns); on hills the partner
  stands at his ground height, not its own; the Baller Fox's raised hock is inside her shin bone, so it can't bend on
  its own; hair, ears, face shapes and clothes don't move yet (spring bones later); run on all fours isn't tuned (the
  hands follow his, from a T-pose rig).

### M2 tuning, round 1 (2026-11-09, user's review)

- User's review: Baller Fox the clear winner; Female sergal's top leaned forward in idle; her walk looked like the
  "foot magnet"; running stiff for both; the fox should take longer strides when running (looks heavy). Order agreed:
  1 and 2 now, then 3 and 4 below.
- 1, done: posture. The neck used to copy his neck's angle (about 9 degrees forward), which suits the fox (her neck
  leans that much already) but pushed the Female sergal's upright neck forward. Now the neck turns by how far his neck
  moves from where it rests on his body. Measured: her neck 1.7 degrees back while copying his idle (1.5 as a
  statue); the fox's unchanged.
- 2, done: feet. They used to stay flat all the time. Now the ball of the foot sits on his footprint and the foot
  pivots on it: the heel lifts as the foot falls behind the hip (up to 35 degrees), the foot hangs toes-down in the
  air (up to 30), levelling as it lands; the Female sergal's toes stay flat while her heel lifts. The fox has no toe
  bone, so her ball of the foot is estimated (30% of the shin ahead of the ankle). Measured: the ball of the foot
  slides at most 0.05 in idle, walk and run, both models.
- 3, next: running loosened up: hip roll and shoulder counter-twist, so the upper body isn't one block.
- 4, next: the fox's longer, lighter run: a per-model stride setting (her legs are a little short for his run
  footprints, so her hips drop to reach them); first piece of her preset (M3).

### M3: Fox preset (done 2026-11-11)

- The roadmap's decision (user, 2026-11-09): one biped-with-a-tail character with presets. So the regular sergal got
  a "Body preset" panel (Legs: Sergal / Fox), shown for him in every mode, remembered (`mixmoPreset2`), kept in Save &
  load (`preset`). Changing it rebuilds him like a character switch (same animation) and clears the rewind history.
- Measured from the Baller Fox GLB (2026-11-11, the user attached the body GLBs). Her rig: hip 1.22 m, knee 0.73,
  ankle at the ground. The raised hock is in the mesh, not the bones, so it was read off the leg's outline: hock at
  0.39 m (32% of hip height), ball of the foot at the ground. Thigh 0.51, shin (knee to hock) 0.50, raised foot (hock to
  ball) 0.38. Stance: thigh 14 deg forward, shin 48 back, foot 31 forward.
- Finding: in proportion, her leg is almost exactly his (30 / 30 / 22 = 0.51 : 0.51 : 0.37). What differs: her legs are
  longer for her upper body (hip to head bone 0.72 m against a hip height of 1.22; he has 73 to his hips and 58 more
  to his head), she stands more bent with the hock high, and copying him shrank her to his hip height.
- Fox preset: legs 40 / 39 / 32, toe 7, hips at 92 (his: 73). Stance per mode: idle 14 / 62 / 79 (thigh / knee /
  hock), walk 12 / 62 / 79, run 24 / 69 / 86, gallop 26 / 69 / 86. Gait scaled the usual way for longer legs: cycles
  per second x0.88, ground speed x1.14 (distance per cycle x1.3); less bounce (walk 2, run 4.5, gallop 2.5). Its own
  slider values (`DEF2F` / `PS2F`), separate from the sergal preset's.
- A model copying him is still sized so its hips are as high as his, now with the preset's legs (`mdlBase`). With Fox,
  the Baller Fox's head is level with his (before, her hips matched his and she came out smaller). Her file height
  (2.75 m) includes the raised tail and ears, so "height" numbers for her are bounding-box heights.
- The camera aims 9 higher for the fox preset (half his extra height, `camAim2`), in 2D and 3D.
- Ball of the foot for rigs with no toes bone: was 30% of the shin ahead of the ankle (0.21 m on the Baller Fox, past
  the tip of her paw at 0.14). Now half way to the paw's tip, read off the vertices the foot bone moves (`mdlFootTip`):
  0.074 m. The Female sergal has a toes bone and is unchanged.
- The model's card tips: the Baller Fox with the Sergal preset suggests Fox; the Female sergal with Fox suggests Sergal.
- Checked (test browser): Sergal preset and the other characters unchanged (4,416 poses identical). His planted paws on
  straight lines: worst 0.05 a frame with Fox legs (0.08 with the sergal's, as before). Turns not measured reliably by
  that test. Baller Fox copying him, hip drop (hips lowered to reach a footprint): idle -0.4, walk -0.2 avg / 1.9 max,
  run 2.2 / 4.3 (Sergal preset: 1.1, 1.3 / 2.7, 1.1 / 3.8). Run on all fours still crouches 40 (not tuned). Pose cost
  per frame unchanged.
- Not done: M2 tuning item 3 (hip roll, shoulder counter-twist); a plantigrade preset for fox_015; the fox's own look
  on his body (still the sergal's parts); run on all fours.

### Model warm-up for the GPU (2026-11-10, user's suggestion)

- User: "ask the GPU to load shaders once the GLB model is added, so the CPU doesn't have to wait when I pull down the
  drawer". Before, a new model's shaders were only built on the first frame that showed it, so showing the view
  froze for a moment. Now `mdlWarm` runs right after loading ("Getting ... ready for the GPU..."): it uploads the
  model's textures, builds its shaders in the background with and without the sun's real shadows (three.js
  compileAsync), then draws one frame with shadows on, which builds the shadow pass's shaders (compileAsync skips
  those). That frame goes to the screen, not off screen: tone mapping is part of a shader's recipe, so an off-screen
  frame built the wrong ones.
- Measured (test browser, view hidden while loading, then shown): the slowest frame when the view appears went from
  0.40 s to 0.02 s with the Female sergal, 0.13 s to 0.01 s with the Baller Fox. With no model, showing the view
  costs nothing either way.
- Fix (user, same day): the model's settings card only appeared after the warm-up finished; it now appears as soon as
  the model is unpacked, while "Getting ... ready for the GPU..." still shows.
- Fix (user's iPhone, same day): "Getting ... ready for the GPU..." never went away. The warm-up waits for the GPU to
  report every shader ready, which on the iPhone didn't happen (or never finishes). The wait is now capped at 4 s;
  after that the message goes and the warm-up carries on by itself. Tested with a warm-up that never finishes: the
  message clears after 4 s and the model's card and the add button work.
- Then made honest (user: "it should be honest about it"): instead of a fixed 4 s cap, the panel counts the model's
  shaders the GPU has confirmed ready ("Getting X ready for the GPU: 1 of 3 shaders confirmed..."). If they're all
  confirmed the message goes; if after 8 s some still aren't, it says so: "The GPU hasn't confirmed 2 of X's 3 shaders,
  and it may not say when. The model works; the first look at it may pause for a moment." It keeps checking for 2
  more minutes and clears that message if the GPU confirms them after all. Tested with a faked GPU that never
  confirms some shaders, and one that confirms late. With the test browser's GPU, every shader is confirmed at once.
- From the user's Safari timeline recording (iPhone, 2026-11-10, 56 s): added the Female sergal at 26 s (unpack and
  texture upload 0.16 s, expected), again at 38 s with "0 of 8 shaders confirmed", then pulled the drawer down at
  47 s: a 0.22 s freeze. Cause: Safari only really builds a shader the first time it draws with it and never reports
  one ready before that, and the warm-up's drawing step waited for that report, so on the iPhone it never ran. Fix:
  the warm-up now draws its two frames (sun shadows on, then off) straight away, without waiting. Test browser: the
  view-appears freeze stays at 0.02 s (was 0.41 s). To confirm on the iPhone: the count should now reach "8 of 8".
- Also seen in the recording: about 11% of the app's sampled time is copying the leg settings object in `relStill`,
  called many times a frame by the leg solver (`{...p}`) (the phone sat at about 30% CPU while walking).
  Fixed 2026-11-10: both leg solvers (sergal `buildRig`, shared `buildRobot`) copy it once per frame (`pStill`);
  `legChain` only reads it. Poses identical (4,416 frames: 3 characters, every animation, 4 terrains). The gain is
  hard to see on desktop Chrome; to confirm with a new Safari timeline recording on the iPhone.
- Found on the way: an old bug in `r3applyLook`, a code comment that swallowed `R.shadows.visible=!real;`, so the
  soft shadow spots never switched off when real shadows were on (both drawn at once). Fixed.

### Several models at once (2026-11-09)

- User asked to load more than one GLB character. The panel ("Import models (.glb)") now keeps a list: "Add a .glb
  file" (several files can be picked at once; they load one after another), and each model gets its own card with
  Remove, Where, Pose, Bones, Size and its details. At most one model stands in his place (choosing it for one moves
  the other back beside him); the others take turns either side of him: right, left, further right, further left
  (120 units apart). With more than three models the panel warns that it can be too much for a phone.
- Tested: Baller Fox, Female sergal and a Mixamo test rig loaded together; the fox and the female copy his moves on
  either side of him, the third stands as a statue; swapping who is in his place; removing one.

### The user's models: files, export settings, body checks (2026-11-09)

The user's model: `D:\Claude_Projects\Blender-5.2-LTS\Projects\sergal\Male\Male_sergal.blend` (Blender 5.2.2), checked
over the Blender connection:
- A regular sergal: one head, two legs, two arms, one tail. The regular sergal character now exists in the app
  (2026-11-09), so the mesh can be fitted onto his skeleton (M4).
- Contents: an empty "Sergal" with four meshes (Object_2-5, about 9,900 faces), one UV map each, custom normals;
  three materials, each a colour texture packed in the .blend (2048, 512, 512 px). mat2 / mat3 have an alpha cut-out
  (Math nodes: transparent below 15% opacity), which is how Blender imports glTF "mask" transparency; the exporter
  writes it back. No rig, shape keys, modifiers or animation. About 30 units tall (30 m in glTF); the app scales on
  import. Originally a glTF file, so GLB is close to lossless.
- Export (File > Export > glTF 2.0): glTF Binary (.glb); Include: cameras and punctual lights off; +Y Up on; Mesh: UVs
  on, Normals on, Tangents off; Material: export, Images Automatic (PNG; not JPEG / WebP); Draco compression off
  (lossy, and needs a decoder); animation / shape keys / skinning: nothing to export.
- Offered: run the export from Blender and verify it by loading the GLB back and comparing faces, UVs, normals,
  textures and transparency.

Female sergal (the rigged one), `...\sergal\Female\female_sergal_clothed.blend` (checked 2026-11-09):
- 107-bone rig (`Object_6`, fingers included; no constraints; all bones deform; bone display shape = Icosphere, not
  exported). Body in 7 skinned parts with 20 shape keys each ("target_0"-"target_18", the importer's names); the
  "Scene" action animates only those shape keys (400 frames). Skinned hair, shirt, shorts, dress (separate meshes:
  could become outfits). Max 4 bone influences per vertex (glTF's limit: nothing trimmed). Normal maps on shirt and
  shorts; the dress uses soft transparency; mouth / teeth / eyes have emissive textures. Armature parent empty is
  scaled 100 (centimetre-style import), harmless.
- Export: right-click "Sergal" > Select Hierarchy, Include > Selected Objects (skips camera, light, Icosphere);
  glb; +Y Up; UVs, Normals, Tangents on (normal maps); Material export, Images Automatic (PNG); Shape Keys on with
  Shape Key Normals; Skinning on, Use Rest Position on; Animation on with "Limit to Playback Range" OFF (400 > 250
  frames); Draco off.
- Fits Stage 7's rigged path (map her bone chains to roles), unlike the male model.

Baller Fox, `...\Baller Fox\baller_fox_006.blend` (checked 2026-11-09):
- 1.97 m (real scale). 111-bone rig (head, jaw, eyes, ears, face fluff, 17-bone hair chain, fingers, breasts, legs,
  10-bone tail); body, face, ears/tail, socks, sweater dress, all skinned, max 4 influences; no animation or shape keys.
  Every material multiplies its texture by a vertex colour that is plain white (no effect). The socks' opacity is 0
  (invisible, maybe intended: the root is named "Redux/No clothes"); the exporter keeps that.
- Leftovers: hidden Cube, a one-vertex junk mesh "Object_125.001", six importer "correction" empties with nothing
  attached, six lights.
- Export: Select Hierarchy on "Baller Fox (Redux/No clothes)", deselect Object_125.001, Include > Selected Objects;
  glb; +Y Up; UVs, Normals on, Tangents off; Vertex Color: None (all white); Material export, PNG; Skinning on, Use
  Rest Position on; Draco off.

Cartoon 4-legged fox, `...\Cartoon 4 legged fox\4 legged fox.blend` (checked 2026-11-09):
- Static, no rig: about 1.5 million faces / 900,000 vertices in 14 pieces (split at 65,532 vertices: glTF's 16-bit
  index limit), 0.84 x 0.80 x 0.73 m. One material: 4096 px colour, metal/roughness (already in glTF's channel
  layout) and normal map. 4 UV maps per piece: colour uses the first, metal/roughness the second, normal map the third
  (they look identical), the fourth is unused. .blend is 103 MB.
- Export (lossless master): Select Hierarchy on "Sketchfab Model", Include > Selected Objects; glb; +Y Up; UVs,
  Normals, Tangents on; Material export, PNG; Draco off. Expect a GLB around 100 MB.
- Too heavy for the app on a phone as it is (about 50x the others). For the app it needs a lighter copy (fewer
  faces, 2048 / 1024 px textures): lossy by nature, so keep the master. It also needs a four-legged skeleton (fits
  the dog / horse work for the taur).

User's own fox sculpt (work in progress), `...\Animal world\models\fox\fox_015.blend` (checked 2026-11-09):
- "Fox_Body": a sculpt, about 148,000 faces (around 15x the male sergal: fine on desktop, heavy-ish on a phone),
  1.06 x 0.83 x 1.24 m, flat-colour materials (orange, dark "sock"; eye white) that export exactly; its colour
  attribute is plain white (unused). "Fox_Body_PoseRig": 8 bones, legs and spine only (Hips, thigh / shin / foot
  L / R, Spine); no head, arm or tail bones yet. Eyes ("Fox_Eye.L/R") are separate and not attached to the rig, so
  they'd stay behind if the spine bends.
- Hidden: a primitive blockout (Fox_Blockout), cap / bandana clothes (not attached), a "WeightSnapshot" body copy;
  three reference-image empties (Refs).
- Before importing: attach the eyes to the Spine bone (select eye, then rig in Pose mode with Spine active,
  Ctrl+P > Bone) or weight them; the rig needs head / arm / tail bones for more than leg poses.
- Export: select Fox_Body, Fox_Body_PoseRig, Fox_Eye.L, Fox_Eye.R; Include > Selected Objects; glb; +Y Up; UVs,
  Normals on, Tangents off; Vertex Color: None; Material export; Skinning on, Use Rest Position on; Draco off.

Clothes (decided with the user, 2026-11-09): import the Female sergal and the Baller Fox body-only first. No need to
delete anything in Blender: the clothes are separate meshes, so the export simply leaves them out of the selection.
- The clothes aren't cloth-simulated now; they're skinned to the bones (move rigidly with the body), like most games.
  Weak spot: a dress or skirt cuts through the legs in a long stride.
- Later, cheapest first: (1) skinned as they are, fine for close-fitting clothes (tops, shorts, socks); (2) spring
  bones in the hem, hair or tail that lag and swing, same idea as the app's thigh spring / head steadiness, cheap
  enough for a phone (the Baller Fox already has a 17-bone hair chain); (3) real cloth simulation: heavy in a phone
  browser, better for frame-by-frame renders in Blender.
- Checked 2026-11-09: the Female sergal's body is complete under the clothes (looked at front, back, side with the
  shirt / shorts / dress hidden; no holes). The Baller Fox's body is complete too (checked the same way, 2026-11-09, with the sweater dress and socks hidden).
- Cheap cloth for phones (researched 2026-11-09, user asked): spring bones first. Short bone chains (hair, skirt
  hem, tails) that lag and spring back (stiffness, gravity, drag), with small sphere colliders on the thighs etc. that
  push them out of the way: the standard for anime-style / VRM avatars, costs a few dozen bones a frame. Build our
  own (the app already has springs; pixiv's three-vrm-springbone exists but is built around VRM). The Female's dress
  has no skirt bones: the app could add a ring of short chains round the hem with leg colliders; the Baller Fox's
  hair chain (17) and tail (10) could swing straight away. Later, if needed: a coarse proxy cloth (a few hundred
  simulated points the detailed dress follows). Full cloth on the real mesh (her dress ~15,000 vertices) is too heavy
  for a phone: Blender renders only. Sources: VRM spring bone guide (wiki.virtualcast.jp), three-vrm-springbone,
  80.lv on a Magica Cloth dress rig.
- In the app, the clothes become outfits to switch on and off.

Leg close-ups (user's screenshots, side view, 2026-11-09), for the skeleton and the fox preset:
- Baller Fox: clearly digitigrade. Thigh, shin and the long raised foot (hock to toes) are about the same length;
  she stands on her toes with the hock high.
- Female sergal: the hock sits low, near the ground, with long clawed toes; closer to a human-style lower leg.
- Male sergal: in between. A long foot angled down to the toes, heel lifted but not high.
- Fox sculpt (fox_015, user's screenshot, mirrored because a reference image was in the way): plantigrade, not
  digitigrade. A thick thigh and a fairly straight shin down to a flat foot (the dark "sock") with the heel on the
  ground, like a cartoon shoe. So the presets need a plantigrade option as well as the digitigrade fox.
- The app's legs share one set of lengths (thigh 30, shin 30, foot 22) and the foot is the short one, so it can't
  match the fox yet. Per-character (per-preset) leg lengths are needed for M3 (the fox preset),
  and the hock height / foot angle should be a preset setting too.

Summary (2026-11-09):
| Model | Rig | Ready for GLB | Before it suits the app |
|---|---|---|---|
| Male sergal | none | yes, lossless | fit to the regular sergal's skeleton (now in the app; Stage 7 non-rigged path) |
| Female sergal | 107 bones, 19 face shapes | yes, lossless | ready (Stage 7 rigged path) |
| Baller Fox | 111 bones | yes, lossless | ready (Stage 7 rigged path) |
| Cartoon 4-legged fox | none | yes, lossless (~100 MB) | lighter copy (faces + textures), a four-legged rig |
| Fox sculpt (fox_015) | 8 bones (legs, spine) | yes | attach the eyes; more bones (head, arms, tail) |

## Characters track (C)

- **C1** Regular sergal: one head, two legs, two arms, one tail ("Sergal (regular)"; the three-legged one is "Sergal
  (OC)"). First version 2026-11-09: Idle, Walk, Run (upright), Run on all fours; turns, spin and the game. Built on the
  sergal builder (see Stage 1). Follow-ups: the pull-apart hands over to him; his own look.
- **C2** Centaur (next character after the models).
- **C3** Sergal taur (below), with horse, dog or big cat body types (below).
- Ideas: gecko skeleton (wall and ceiling climbing), new creatures, colour-coded sergals (below).

### C3: Sergal taur (idea, 2026-11-08, after the centaur plans)

- A sergal upper body on a horse or dog body. Dragging his behind adds more legs, without limit.
- Gaits: walks like a normal horse, a normal dog, and (with many legs) a centipede.

### C3 body types: horse, dog or big cat, sized by weight and leg length (idea, 2026-11-11)

The user's idea: the taur's lower body could be a dog or a (big) cat instead of a horse, and its animation, weight
and speed should follow from how big / heavy that body is. To be designed when C3 starts.

Gait sets to build (each a level of the animation, slowest first):
- Horse, 5: stand, walk, trot, canter, gallop (some breeds add more, e.g. pace, the Icelandic tölt).
- Dog, about 6: stand, walk, trot (its long-distance gait), pace (same-side legs together; tired or long-legged
  dogs), canter, gallop (rotary; sighthounds add a double suspension, all four feet off the ground twice a stride,
  once stretched and once bunched, the back flexing).
- Cat, about 4-5: stand, walk (close to a pace, back paw lands in the front paw's print), short trot, bound / rotary
  gallop with double suspension (cheetah-like, the spine doing much of the work); pounce / leap as its own action.

Sizing rule (Froude number, Fr = speed² / (gravity × leg length)): animals of very different sizes change gait at
about the same Fr, walk to trot at about 0.5, trot to gallop at about 2-3. So from a body's leg length the app can work
out where its gaits switch, and its step rate goes roughly with 1 / √(leg length) (short legs patter faster).
Weight sets posture and bounce: heavy = straight column legs, stiff back, long ground contact, relies on trot and canter;
medium (dog) = springier legs, the back helps in the gallop; light (cat) = crouched legs, very bendy back, skips the
middle gears and bounds.

The taur twist: the sergal upper body sits on the front like a forward-leaning rider, so the front legs carry more.
Horse copes (horses already carry about 60% up front); a dog body wants the shoulders more upright and favours the
trot; a cat body's bendy-back bound fights the heavy torso, so it gallops more like a lion than a house cat (less
flex, shorter time in the air).

How it could work in the app: a body gets a leg length and a weight; from those the gait switch speeds, step rate,
time on the ground, bounce and back flex are worked out, instead of tuning each by hand. The same rule could size an
imported model's stride (M2 tuning item 4, the fox's heavy-looking run: her steps were too short and slow for her legs).

Inspiration: "Horse" (https://www.typescript.dev), shared by the user 2026-11-11. A 100% procedural horse built from
signed-distance fields and rigged automatically on page load, with five gaits (stand, walk, trot, canter, gallop; keys
1-5), A / D steering, a speedometer in km/h, rear up (Space, or tap the horse), skeleton x-ray (X) and sound. Worth
borrowing: the speedometer (shows how fast each gait is) and rear up. Its front page doesn't say how its footfall
timing works.

### Creature ideas (2026-11-08)

User's list (question marks are the user's own open questions):
- Snake: animations.
- Spider: animations.
- Bird; bird flying?
- Bird humans?
- Spider queen: like the centaur, but a humanoid woman's top half on a spider's body.
- Mermaids?

### Colour-coded sergals (idea, 2026-11-08)

- Each of the two sergals that make up the merged one gets its own colour, so you can tell which one is which.
- When merged, you see the two halves meet at the centre (the colour line runs down the middle).
- Maybe tan and grey by default; colours chosen with a colour picker.

## Animation soundboard track (A) ("soundboard" for animations)

- A panel of big buttons showing the recommended next animations from the current one, instead of picking from the
  dropdown.
- The suggestions come from a decision tree whose rules the user writes (for example: from "run on all six", suggest
  "Over", "180 swap ends" and "run on five, tail up"). Predetermined, not guessed by the app.
- Rules are part of the character data, so each skeleton has its own tree; a rules editor lives in the app.
- **A1** robot flow (user's design, 2026-11-08; `<~>` = suggested both ways, `<>` = a toggle button):
  - T-pose <~> Idle (upright) <~> Walk on three
  - Walk on three <> tail up / down toggle (= Walk on two, tail up)
  - Run (upright) <> tail up / down toggle (= Run upright, tail up)
  - "Probably the same for the other variants" (to confirm with the user; possible pairs from the current modes:
    Run on all six <> Run on five (back tail up); Run on five (front tail up) <> Run on four (both tails up)).
  - The user's note "(where the rest of the buttons:" was cut off; ask what it was meant to say.

## Foot planting track (F) (agreed 2026-11-08, not built yet)

From research on how games stop feet sliding (user asked whether studios snap feet to the ground or just speed the
walk cycle up with the movement). Finding: they do both, in layers. Matching the cycle to the ground speed removes most
sliding on flat ground; foot IK is a smaller layer on top for slopes and steps, and a clean-up for what's left.

Where the app is now:
- "Feet follow ground" on (default): the footstep planner pins each paw to a world spot during its stance and the leg
  solver reaches it there (`planFootstep`, `solveLegIK`). No sliding, but every leg is always IK-driven.
- Off: the legs just play their swing (`legChain` with `q.lt`) and the body rides at `ground(0,0)`. Stride swing and
  Ground speed are separate sliders and nothing ties them together, so the paws slide. Rough hand estimate with the
  default leg lengths and angles: in Walk the planted paw sweeps about 60 units while the body moves about 34; in Run
  about 93 against 49. So the paws slide backwards about twice as far as the body moves ("moonwalking"). Not measured
  in the app; ignores leg turn and splay.

Agreed plan (user chose to put it on the roadmap instead of building it now):
F1. Three modes instead of the on/off button:
   - Off: pure animation, no IK at all.
   - Height only: the paw is moved up or down to the ground, never pinned sideways. Handles hills and steps without
     the "magnet" feel. Lighter, and what many games use.
   - Full plant: today's behaviour (stays the default).
F2. Match stride to speed when paws aren't pinned (Off and Height only), with a choice of direction:
   - Speed follows legs: ground speed worked out from how far the paw sweeps while planted (like Unreal Lyra's "match
     play rate to speed").
   - Legs follow speed: the stride angle is scaled to fit the current ground speed (like Unreal's stride warping).
F3. "Plant strength" slider (0-1) instead of a hard switch: blends the animated pose with the pinned pose, so changing
   mode doesn't make the legs pop (how studios fade foot IK in and out).
F4. Plant only when slow (option): pin paws in idle and walk, let run and gallop use the animated legs, since the paws
   are mostly in the air there and the IK mainly adds a risk of knees flipping.
F5. Foot-slide readout in Dev mode: how far each planted paw slides per step, live, so the mismatch shows while tuning
   sliders. Can reuse the planted-paw test from `full.py` (a paw counts as planted below rest height 3.25).

Notes:
- Robot rule "a planted paw never slides" must still hold in the default mode; Off and Height only are opt-in looks
  that knowingly allow some slide (with stride matching keeping it small). full.py should keep testing Full plant, and
  could test the stride-matched modes with a looser limit.
- Digitigrade legs (sergal) are where plain two-bone IK struggles (three segments, knees can flip), so Off or Height
  only may look better on him than on the robot.
- Golden frames: Full plant must stay unchanged; the new modes need their own golden frames once they exist.
- Sources: Kovar, Schreiner & Gleicher, "Footskate Cleanup for Motion Capture Editing" (SCA 2002); Rune Skovbo
  Johansen, "Automated Semi-Procedural Animation for Character Locomotion" (2009 thesis, Unity); Unreal Engine Pose
  Warping docs (stride / orientation / slope warping); van den Heuvel et al., "The Right Foot in the Wrong Place"
  (Half-Life: Alyx, SIGGRAPH 2021 talk); Holden et al., "Phase-Functioned Neural Networks" (SIGGRAPH 2017).

## Pooltoys track (P) (ideas, 2026-11-08; P1 lab built 2026-11-11 and 2026-11-12)

- **P1** Pooltoy water. The lab is built (below); the water inside Mixmo and the water particles are still to do.
- **P2** Pooltoy characters (ring and no-ring, inflating, deflated, packing): ideas only, below. Deflating researched
  2026-11-12 (not built): see "P2: deflating research" below and `docs/pooltoy-deflate-research.md`.

User's ideas:
- Water or air inside? (open question) Both could exist as amounts: air sets how full and round the body is,
  water adds the slosh (the faked-slosh plan in the long-term goals).
- Two pooltoy characters: one is a ring pooltoy (a hole through the middle of his body, like a swim ring); the other has
  no ring in the centre of his body.
- Inflating: connect a green garden hose to his mouth, or to a plastic valve on his belly button.
- A deflated state (open question): flat, crumpled, lying on the ground.
- Packing: deflated pool toys go into a box? a bag? a resealable plastic bag with a zip slider on top (like the ones
  IKEA sells)? (open question)

Notes for later (not decided): a garden hose suggests water rather than air, so the hose could fill him with water and a
pump (or blowing) with air; filling would be one amount from 0 (flat) to 1 (full) that drives the body's thickness,
with wrinkles when low. Packing could be a set of fold poses rather than a real cloth simulation.

Air vs water (discussed 2026-11-08):
- Air is not simulated as particles: it weighs almost nothing and evens out almost instantly, so it's one number per
  body (or per chamber): pressure = amount of air compared with the room inside. Water is the part that sloshes.
- What air shows comes from the skin: inflating puffs the body up; underfilled it wrinkles, sags and folds (a
  half-inflated leg buckles under his weight); pressing one part bulges another (the air has to go somewhere);
  the bounce and jiggle come from the springy skin; a leak slowly lets him slump (ties into the deflated state).
- Chambers: real pooltoys often have separate chambers (e.g. ring and body), each with its own pressure.
- With water and air both inside, the air is the space above the water line, plus bubbles when shaken or filling.
- Blender: its cloth simulation has a "Pressure" setting that inflates a closed mesh like a balloon, so an export
  could use that for the air instead of particles.

Why a big pooltoy fills unevenly (user remembered the far end filling late):
- Not air travel time (pressure evens out across 2 m in a few thousandths of a second). It's the material.
- Rubber (balloons): hard to stretch at first, then suddenly easier, so one bulge balloons out fully and travels
  along a long balloon.
- Vinyl / PVC plastic (most pooltoys): barely stretches; a flat toy unfolds instead. Parts near the valve open first;
  far parts lie folded under their own weight and creases pinch the air passages, so arms and legs flop open late,
  sometimes with a pop. Narrow joins inside (e.g. a thin neck between body and leg) slow it more. Once unfolded it
  stops growing and just gets firmer. Gravity matters a lot for vinyl.
- Possible app approach: each body part gets its own fill amount, reached later the further it is from the valve
  (mouth or belly button); pinched creases make it stop-start. No real air simulation needed.

Look: transparent tinted vinyl, 50-80% opaque (user's idea):
- A classic pooltoy look; doable in three.js: see-through tinted material with a shiny highlight; inside faces drawn
  first so the far wall shows through the near one. Shows the water line and bubbles through the skin.
- Tricky part: overlapping see-through parts (an arm in front of the body) can draw in the wrong order; needs care.
- The material only changes the look; inflating works the same as for opaque vinyl.

### P2: deflating research (2026-11-12, not built)

The full write-up (material facts, air, water while crumpling, build plan, lab review, sources) is
`docs/pooltoy-deflate-research.md`. The short version:

- Vinyl folds, it doesn't shrink: a deflating part gets flatter and wider (a tube pressed flat is 1.57x as wide), and
  the spare skin wrinkles. Wrinkles are worst half-inflated.
- Two phases: firm to slack in seconds with almost no change in size; slack to flat only when the air is pushed out.
- A limb's strength is pressure x radius cubed; past it, it folds at one spot like a hinge and unfolds again. Thin
  limbs flop first. Folds pinch the passages and trap air or water behind them.
- Sealed air moves instead of squashing. Water sits lowest, holds the skin round below the water line, and with no air
  above it there is no water line: a waterbed wobble.
- Plan (approach A): no cloth simulation (replaced for the empty floats by PF-3b's cloth, 2026-12-07). Per container an amount of water and an amount of air; a flatness per part
  (flattens across a seam direction, widens); the lab's water maths and per-pixel cut done in the part's un-squashed
  space; limp joints as short point chains; openings that pinch; wrinkles as shading only. WebGL only: the user's
  iPhone has no WebGPU (user, 2026-11-12). Replaced 2026-11-13 (user): WebGPU where the browser has it, WebGL as the
  fallback and on a switch (P2-w).
- To test first in the lab: an Air slider, a valve switch, "Press him", and deflate / pick up / re-inflate moves.
- Decided (user, 2026-11-12): seams front and back, like a cookie. They follow the sides of his body (outside and
  inside of arms and legs, under the armpits), with no seam round the waist like a belt (clothes may come later). So
  every part flattens front to back and he deflates into a flat cut-out of himself. The tail and muzzle, which stick out
  front and back, are left and right panels that fold over against the body.
- Decided (user, 2026-11-12): deflated (popped, or all air gone, a little water trapped) he looks like a pile of
  clothes. The flat cut-out is him laid out; dropped where he stood he comes down on himself in soft folds, with the
  leftover water as small tight bulges in the lowest folds. Plan: limbs and a two- or three-segment body as point
  chains that stack on the ground; a small cloth cage only for the deflated state if that doesn't read as a pile.
- Decided (user, 2026-11-12): once popped or deflated, the player can summon a green garden hose (water) or a super
  powerful bicycle air pump (air). A button lays him out flat first; without it he stays crumpled and is refilled from
  the pile. The button can be undone (planned as a two-way switch, Crumpled / Laid flat, that brings back the same
  pile). Air is what lets him stand again; water alone leaves him a full blob on the ground.
- Open questions for the user: how heavy the water acts; whether a slack toy can walk; after a pop, does the hose or
  pump also patch the hole, or does he leak until patched.
- The two lab files had drifted apart (`pooltoy-water-lab.html` with Game mode, `pooltoy-water-lab-with-textures.html`
  with the Improved physics). Merged 2026-11-12 into `pooltoy-water-lab.html`, with both fixes.

### P2: build plan and progress (2026-11-12)

The plan, with what is built and how it was checked, is `pooltoy-deflate-plan.md`. The short version:

- Steps: P2-0 checks; P2-a amounts; P2-b one part flattens (Capsule, Flat slider); P2-c air, valves, "Press him";
  P2-d openings pinch; P2-e limp joints; P2-f the pile, Pop, Crumpled / Laid flat; P2-g hose and pump; P2-h
  wrinkles and the no-air look; P2-i landing splash and free fall; P2-j ground surfaces; P2-k overpressure;
  P2-w WebGPU with a WebGL fallback and switch (2026-11-13).
- Built 2026-11-12: **P2-0** (`lab.py`, the lab's kept test) and **P2-a**. The lab now measures any body's real
  size (this toy: 112.4 L; before, overlapping balls were counted and it read 406 L, differently per part); water
  keeps its real amount through a joint; the Water slider pours the difference once instead of topping up every
  frame; no water is deleted; air, room and spilled water exist as amounts (sealed and firm for now); containers,
  pour order and the two valves come from the body's description (`DESC`).
- Removed from the lab 2026-11-12 (user asked): the Standard fake water and the "As before" physics. The water is
  always the Researched one with what was called Improved. "Each limb its own / One shared" stays.
- Decided (user, 2026-11-12): several pooltoy characters with different body shapes; water leaks out of holes like
  air (an open valve, or a pop) and the spilled water is seen; the hose or pump patches a pop, and a Reset makes him
  as good as new; two valves, the belly button and the mouth (inside the jaw on characters with a hinged jaw),
  opened separately; the water acts light and cartoony (adjustable); a slack toy both can and cannot walk, on a
  switch ("can" is roughly a god mode in the game), judged once it can be seen.
- Ideas with their own steps (user, 2026-11-12):
  - **P2-i** landing splash: landing from a jump or fall sends the water splashing vigorously, like a pebble thrown
    into the middle of a pond (adjustable); jumping puts the water into free fall; an old / new switch to compare.
  - **P2-j** ground surfaces: he is usually on grass; what he lands on changes the landing. Later.
  - **P2-k** overpressure: at 100% air, filling him with water squeezes the air inside; how much pressure he holds
    depends on his skin and seams. Planned as: pressure from the amounts, taut skin, a seam strength per character,
    and what gives (valve plug, a hissing seam, a pop). Can start with P2-c; bursting needs P2-f.
- iPhone (user, 2026-11-12, lab with P2-a): the Test run shows 58, usually 59 to 60 frames a second; pressing a move
  button dips it to 55 for about a second (most likely Safari handling the tap; not confirmed).
- Built 2026-11-13: **P2-b**, one part flattens. Look > Body > Capsule, then Deflate > Flat (0 round, 1 flat): he is
  pressed front to back in his own directions and widened so the skin round him keeps its length (1.38x at 0.5,
  1.58x fully flat); the water holds him open (with 45% water he stops at 0.72) and its level rises; the Water
  slider only pours what fits; the air goes out and back as if a valve were open (stand-in until P2-c). Done in
  the maths (two numbers per part: reach along the surface, volume shrink) and in the vertex shaders, with the
  "inside this part?" check un-squashed. Flat 0: the Test runs and the pictures are identical to before. Greyed out
  on the toy (P2-c flattens every part). To read on the iPhone: the frame rate at Flat 0, 0.5 and as flat as it goes.
- Decided (user, 2026-11-13): **WebGPU** where the browser has it (the PC / Mac testing side), **WebGL** as the
  fallback, and a switch to run WebGL on a PC. Planned as **P2-w**: three.js's WebGPU renderer doesn't run custom
  GLSL shaders (they must be rewritten in TSL), so either one TSL drawer for both (risk: its WebGL 2 fallback may be
  slower on the phone than today's) or today's WebGL drawer kept plus a WebGPU one (two copies of the shaders). A
  short trial (P2-w0) would decide. Shelved by the user the same night: the lab stays on WebGL; next is P2-c. Also noted: Safari 26 (iOS 26) has WebGPU, so a phone on iOS 26 would pick it too
  unless told otherwise (question for the user).

### P3: textured and imported (GLB) pooltoys (plan, 2026-11-12; not built)

Until now the roadmap only had this in pieces (the long-term goal's "transparent, rigged characters" and "simple
inside shape that follows the bones"; water on Mixmo's own tube characters; GLB import in M1 to M3). Nothing joined
them. The full write-up is `pooltoy-deflate-plan.md`, section 8. The short version:

- The lab's toy is tubes and balls drawn from formulas; a GLB model is a textured, skinned mesh. The amounts, the
  flatness numbers, joints, valves, limp limbs and the pile carry over. The lab's exact water drawing does not.
- On a GLB model: see-through skin tinted by its own texture, with the print solid and the clear vinyl see-through
  (texture alpha or a mask); a hidden inside shape of tubes and balls on its bones for the water amounts; water
  drawn with the mesh itself (the "liquid in a bottle" trick, close but not exact where limbs overlap); flattening
  by squashing each bone's part, so textures and painted details ride along with the skin; wrinkles as bumps on its
  material; valves marked by name in the file (`valve_belly`, `valve_mouth`).
- Cost on the iPhone is unknown (five draws of a 70,000-triangle model a picture); to be measured.
- Order: P2-b as planned, then a short GLB trial (P3-0) before P2-c, so the tube-only shader work isn't built twice.
- Decided (user, 2026-11-12): the deflated look is "a deflating balloon animal, only huge"; no cloth simulation (replaced for the empty floats by PF-3b, 2026-12-07).
- Settled (user, 2026-11-12): "painted textures" are the printed and hand-painted designs on the skin; pooltoys will
  be both tube-built and GLB, with GLB export from inside the app, so the rules are built once with two drawers
  (tubes, mesh); textures don't mark see-through areas yet (future models will; needed from P3-a, not for the
  trial). Test models for the trial: `baller_fox_body.glb` (3 pieces, 70k triangles, 111 bones with a jaw; the one
  to start with) and `female_sergal_body.glb` (9 pieces with teeth, tongue, jewels and hair inside or on the head:
  the harder test). Neither has any see-through information.

### Into Mixmo (2026-11-14)

The lab's code is now a marked **pooltoy block**, copied into `Mixmo.html` by `pt_sync.py` (three generated parts:
scoped CSS, a `<template>` with his panel, and `function PT_make(HOST)`). On its own, the lab runs exactly as before; in
Mixmo it is the **Pooltoy** character, drawn in Mixmo's own 3D scene and driven by Mixmo's controls. Edit the block only
in the lab; `pt_sync.py --check` says whether Mixmo has the current one. Plan, steps and checks:
`docs/mixmo-pooltoy-merge-plan.md`.

### PF-3c: Wearing and handling pooltoys (plan, 2026-12-07; not built)

The user's plan: characters (the sergal first, then every humanoid / anthro added later) pick a pooltoy up in any state,
also while he is still leaking, and wear him around the hips. Items marked (default) were proposed by Claude and not
changed by the user.

**Picking up and wearing, by state** (blends gradually, following his firmness; he keeps leaking while worn)
- Firm: picked up by the handles or neck; worn, a solid ring that bounces with each step.
- Leaking: scooped up, droops over the arms; worn, sags, tilts and slides down, the neck flops, drips leave a trail.
- Limp: picked up by a fold, dangles; worn, a cloth skirt pinned at the waist, draped over hips, legs and tail. Uses the
  crumple cloth (`CR`), which must learn to collide with the wearer's body (capsules).

**Staying up**: depends on the size of the hole against the waist (user). Smaller than the hips: stays up. Bigger: slides
down with each step, faster when running; the tail can catch it, or a paw holds it. A fit slider changes the hole. His
water slows the wearer, with a slider (user), and pulls the ring down too (default).

**Dressing animations** (user), for pooltoys and later for clothes: dressing himself, being dressed by another character,
undressing himself, being helped to undress. Also for crumpled and nearly crumpled pooltoys.
- On: steps in and pulls up, or over the head. Off: slides it down and steps out, or lifts it off. Helper: holds it open,
  lowers it, lifts it off.

**After taking him off, five choices** (user)
1. Lay on the ground, fold, shelve.
2. Lay on the ground, fold, leave there.
3. Toss at the ground.
4. Just drop.
5. Toss in the air, mischievously (default: firm spins and bounces; limp flutters down, may land on someone's head).

**Folding and shelving** (user): anyone can fold him like clothes, as a sign of respect, and shelve him like a book.
- "Fold when below" slider (user; default 0-50% firm, starting at 15%). Firmer than that: squeezed down first.
- Steps (default): lay flat and smooth; press out the last air with a soft hiss (water drains first); fold in flippers,
  tail and neck; in half twice; a pat and a small bow; onto the shelf upright, his colours and one eye on the spine. Set
  fold poses, not loose cloth. Reversed to take him down: unfold, shake out, refill. God mode: peeks or wriggles.

**Pooltoys wearing pooltoys** (user): the wearer needs a waist; the worn one needs a large enough hole and / or to be
categorised as wearable (default: a Wearable tag, which lets a tight fit stretch a little).
- The first Pooltoy wears a ring at the hips, not caught between hand and arm. It goes on from above or below, with the
  tail first, last, or not through. From above, both arms go all the way through. How it sits (default): from below with
  the tail through, or from above without, it is above the tail, rests on it and stays up; the other two ways it is under
  the tail and slips more easily.
- Both can leak (default): firm in firm is snug; a limp one worn is a skirt; a wearer going limp drops his ring; a wearer
  inflating gets stuck in it; both limp make one pile.
- Unicorn and flamingo have no waist: they wear around the neck, once the ring is shrunk to fit.

**Shrinking and growth torches** (flashlights; user): the shrinking torch makes a pooltoy small enough to wear around
another's neck; the growth torch brings him back to his usual size. So loops are allowed, and can recurse.
- (default) Hold the beam on him; the size stays until the other torch; growing stops at his usual size. Only the one in
  the beam changes: shrink the wearer and his ring falls off. Firmness % is the same at any size.
- Chain (default): A wears a small B, who wears a smaller C; all real, so the iPhone limits how many.
- Endless loop (default): A wears B, who wears A, smaller each time. Copies are only drawn; depth slider, starting at 5.

**Build order**
- [ ] **W1** Dev mode: the user grabs, tosses (also at the ground) and flings him by hand, in any state.
- [ ] **W2** Sergal and pooltoy in one scene, the user controls the sergal (shared with merge M4b and M5).
- [ ] **W3** Wear on the hips: slipping, fit and water weight sliders, cloth against the body.
- [ ] **W4** Pick up, carry, dress and undress alone.
- [ ] **W5** The five choices: fold, shelve, toss, drop.
- [ ] **W6** Two pooltoys: wearing each other, torches, chains and loops. Needs leaks on the first Pooltoy, and merge M5.
- [ ] **W7** Helpers: needs two independent characters (the sergal's state is global today: the biggest rework here).
- [ ] **W8** Real clothes, and the other anthros (each gets a waist, paws and body capsules to fit).

**Touches the rest of the roadmap**
- Merge M4b / M5: the same work as W2 / W6, build once. Merge M7: pooltoys can't rewind, so rewind is off while worn.
- Models track, clothes: outfits and cheap cloth reuse this attachment and cloth.
- PF-2 (pond) and G-d (rivers): a worn float keeps the wearer afloat; needs swim animations.
- PF-3 (popping): spikes or crocodiles can burst him while held or worn. P2-c c6 (Press him): a hug pushes air out faster.
- Game plan: monkey bars share the paw grab; companion orders could add pick up, wear, throw.
- Robot, centaur / taur and the three-legged sergal need their own waist spot. The first Pooltoy has no hole: carried only.
- P2 "packed into a box or bag" and the hose / pump join here as more places to put him and ways to refill him.

### PW: a second water sim (plan, 2026-12-07; PW-1 built)

A switch, **Water: Now / Splashy / Real**:
- Now: today's tilting surface with waves. Splashy: the same, and hard landings throw off a few hundred drops that fall
  back in. Real: all the water is particles.
- Researched: Web Ocean is an FFT wave pattern (looks good, reacts to nothing). Tidewater adds a real shallow-water sim
  where waves wash up the sand: the part to borrow for the pond and rivers (PF-2). Neither does water inside a toy.

Steps:
- [x] **PW-1** The iPhone particle test (user's idea; he guesses 4,000-5,000): in the lab, "Particle water test". FLIP water
  inside the actual pooltoy, by the processor and by the graphics chip (WebGL2), more and more particles; the most at 60
  and 30 fps; then 3 minutes of heat. Code: the lab's `PW` / `pw...` (LAB ONLY, so not in Mixmo). Test: `tests/pooltoy/particles.py`.
  Known: in the first Pooltoy (tall legs), hard running squashes the water into his feet; the floats keep their volume.
  Moving limbs don't push the water yet, and flat / crumpled bodies aren't handled.
- **Result** on the user's iPhone 15 (iOS 18.5 Safari, private tab, on battery, 2026-12-07; unicorn, 109 L, view 730 x 876 px):
  60 fps without particles.

  | Particles | Graphics chip | Processor |
  |---|---|---|
  | 1,000 | 40 fps | 40 fps |
  | 5,000 | 40 | 37 |
  | 10,000 | 40 | 30 |
  | 15,000 | 38 | 25 |
  | 20,000 | 36 | - |
  | 30,000 | 34 | - |
  | 40,000 | 31 | - |
  | 50,000 | 28 | - |

  3 minutes on the chip: 40,000 -> 32,000 (18 s) -> 25,600 (27 s), then steady at about 32 fps. The drops came too early to
  be heat. So: use the chip. The particles aren't the limit: both methods fall to 40 fps with only 1,000, a fixed cost
  both share, and 1,000 -> 40,000 adds only about 7 ms a frame.
- [x] **PW-2** Find and fix the fixed cost. Cause not known. Suspects: his inside picture made every frame (`pwInside`, 2.8 ms
  in the test browser, so not enough alone), or the off-screen passes that turn particles into smooth water (`pwDraw`).
  Plan: a 1-minute test that switches off one part at a time.
  Built 2026-12-07: "Find the 40 fps cost (1 minute)" in the lab's Particle water box (`PWX` switches, `pwFixStart`).
  13 steps of about 4.6 s at 1,000 particles on the chip: none, all on, then one part off each (inside picture, its
  upload, simulation frozen / 1 step / 4 pressure rounds, no drawing, no smoothing, no final picture, no depth, quarter
  size, all three off). Test: `tests/pooltoy/pw2.py`.
  **Result** (iPhone 15, 2026-12-07): all on 45 fps, particle code 15.1 ms; without the inside picture (C) 60 fps, 0.7 ms;
  nothing else mattered (sim frozen 46, no drawing 46, quarter size 42). The cost was `pwInside`, made whole in JS every frame.
  **Fix** (2026-12-07): not made at all while no ball has moved; otherwise a third a frame (`PWC.SLABS`, slices along z),
  each ball only over the cells it reaches, the square root skipped where a deeper ball already covers the cell; uploaded to
  the chip only when changed (`PW.sdNew`). Test browser: 2.8 ms -> 0.35-0.44 ms. Held still it equals the whole picture
  exactly (pw2.py). Note: the unicorn's neck, tail and head sway even standing still, so it keeps working while he idles.
  **Re-run** (iPhone 15, 2026-12-07 15:24 UTC): all on 59 fps (slowest frames 53), particle code 1.6 ms (was 15.1);
  every step 57-60. Fixed.
  **Full test after the fix** (iPhone 15, 2026-12-07 15:30 UTC, unicorn 109 L):

  | Particles | Graphics chip | Processor |
  |---|---|---|
  | 1,000-7,500 | 60 fps | 60 |
  | 10,000 | 60 | 59 |
  | 15,000 | 57 | 46 |
  | 20,000 | 51 | 37 |
  | 30,000 | 54 | 25 |
  | 40,000 | 50 | - |
  | 50,000 | 42 | - |
  | 70,000 | 42 | - |
  | 100,000 | 38 | - |

  Graphics chip: 60 fps up to 10,000, still 38 fps at 100,000 (the most the test tries). Processor: 60 up to 10,000,
  falls off fast after. So the goal "10,000 on the chip at 60" is met. The heat test ran on the processor by mistake (a
  tie at 10,000 went to the first method tried; ties now go to the chip): 10,000 -> 8,000 at 9 s, then 60 fps to the end.
  **Second full run** (2026-12-07 15:41 UTC, view 730 x 406 px, smaller than the first run's 636): chip 60 fps up to
  30,000 (15,000: 60, 20,000: 59, 30,000: 58, 40,000: 52, 50,000: 43, 100,000: 39); processor the same as before (60 up to
  10,000, 26 at 30,000). Heat test on the chip, aiming for 60: 30,000 -> 24,000 (27 s) -> 19,200 (36 s), then 59 fps to the
  end of the 3 minutes (worst 54). So about **20,000 on the chip holds 60 fps for minutes** on the iPhone 15; the start
  figure depends on view size, so a smaller view isn't a fair comparison with the first run. PW-1 / PW-2 closed. Suggested goal (Claude; the user hasn't said): 10,000 on the
  chip at 60 fps, which leaves room for the sergal and a second pooltoy. Private browsing and battery are unlikely causes
  (the same run reached 60 fps first); the user may still compare in a normal tab, plugged in.
- [ ] **PW-6** Power saving (user's idea, 2026-12-07, after PW-2's 40 fps bug). A switch **Power: Full / Saver**, remembered.
  The old 40 fps was extra work, not saving, so Saver does less on purpose instead: a steady 30 fps (draw every second
  screen refresh, so the maths, particles and drawing all halve); fewer particles (e.g. 3,000 instead of 10,000, the way
  PW-4 scales down); and no drawing at all once he and the water have settled (as Mixmo skips unchanged frames). Lower
  resolution is optional: quarter size made no difference on the iPhone in PW-2 (step L). The readout says "Saver" so it
  isn't taken for a slowdown. Done when: Saver holds 30 fps steadily, and the 1-minute and full tests note which mode ran.
- [ ] **PW-3** Splashy, in the block (so also in Mixmo), and the splash when he lands in a puddle or the pond.
  Planned 2026-12-07: `docs/pw3-splashy-plan.md`. S1 drops thrown from the surface (where the wave grid moves up fast),
  bouncing off the skin (`pwSd`) and rippling back in; S2 the pebble and free fall (P2-i, folded in); S3 drawing; S4 puddle
  splash (pond waits for PF-2); S5 switch, Mixmo, `splashy.py`, iPhone.
  **Built 2026-12-08: S1 to S3 and the switch** (Water: Now / Splashy, Splash strength). Details and counts in the plan.
  Next: the iPhone by eye and the 1-minute test with Splashy on; then S4 (puddle splash) and the rest of S5.
- [x] **PW-4a** Real's look (user, 2026-12-08: "they kinda look like sand", "the water leaking out"), lab only. Smooth, see-through,
  glossy; every pixel kept inside his skin with the inside picture; loose particles are small drops; flattened parts
  (flippers, deflating) are flat in the inside picture too (`pwFlat`, in the block, so Splashy has it). One switch, Water:
  Now / Splashy / Real, at the top of the lab. The user keeps all the kinds side by side for now. Not yet: the
  iPhone's frame rate with the new look; seen edge-on, the surface's outlines are still a little blocky; by the graphics
  chip the water stands about 2 cm higher than Now's; changing his water while Real is on needs Real switched again.
- [ ] **PW-4** Real, scaling itself down. In busy scenes particles "mysteriously disappear" while the water level stays (user):
  the level comes from his litres, not the count. (default) The deepest go first, with today's water filling in behind
  them; a few at a time as the frame rate drops, back from underneath when it recovers; brought back just before flips and
  other big moves; with several pooltoys the nearest keeps the most; none left = Splashy.
- [ ] **PW-5** The pond and rivers (with PF-2): Web Ocean's look plus Tidewater-style flow, so he makes ripples and wakes.

### P1: Pooltoy Water Lab (2026-11-11; second and third versions 2026-11-12)

The full write-up (plan, what changed, numbers, limits, sources) is `docs/pooltoy-water-research.md`. The short version:

- What it is: its own single-file app, `pooltoy-water-lab.html` (artifact "Pooltoy Water Lab"), not part of Mixmo
  yet. A see-through pooltoy (or a plain capsule) made of fat tubes and balls, with buttons for the test moves (Stop /
  Walk / Run, turns, Spin, Jump, Drop, Flip), a "Test run" that plays them all, "Drag: shake him", slow motion, and a
  readout (tilt, level, bowl, acceleration, how full each part is, frames per second). Built as a lab first, like the
  Haptic Lab, because the water needs its own shader and a body that can jump, drop and flip.
- Two versions on one toggle (user's decision, 2026-11-11), same body and moves:
  - Standard fake: the usual game "wobble" (speed pumps a sine wobble that fades). Nothing special on stops, spins
    or drops.
  - Researched: the surface sits square to the gravity the water feels (gravity minus his acceleration) on a lightly
    damped spring paced by the container's size; spinning and hard landings push it up the walls as a bowl; in the
    air it is weightless.
- User's review (2026-11-12): Researched is the one. The shared surface felt unnatural (limbs filling from nowhere),
  so: each limb its own container, filling only when water could really get in.
- Each limb its own container (built 2026-11-12): body, neck + head, each arm, each leg and the tail hold their own
  water, each with its own level and its own surface spring (small limbs slosh faster). Water passes between a limb
  and the body through the opening at its joint, only when it reaches the opening, running from the side where it
  stands higher to the lower one (faster with more height, none while weightless). Seen: legs and tail level with
  the body; arms stay empty until water reaches the shoulders; a sudden stop no longer fills the forearms; upside
  down the legs drain through the body into the head and the arms fill; flipped back, water stays trapped in the
  hanging arms until he is tipped again. The total amount stays exactly the same. A switch "Each limb its own / One
  shared" keeps the first version for comparison.
- Third version (2026-11-12, merged from two sessions the same day): a Physics switch Improved / As before on the
  Researched water. Improved adds real waves on the body's surface (a 32 x 32 grid of water columns, passed to the
  shader as a small texture), damping like real water (smaller and shallower parts settle sooner, big sloshes die
  faster) and ripples where water comes through a joint. Also Game mode (Mode: Game / Lab), taken from Mixmo: WASD
  run, Shift or the arrows walk, a floating joystick in the left half of the view on a phone, flick for an about-turn,
  circle the stick for the secret Spin; Jump, Drop and Flip stay as buttons. Details in `docs/pooltoy-water-research.md`
  and `docs/pooltoy-deflate-research.md` (section 6, the review of Improved).
- Drawing, changed from the plan: not the Half-Life: Alyx vertex push (it can't show a bowl inside one tube and steps
  when the water is level in an upright body) but a per-pixel cut on an inner copy of the body, with the surface
  placed at its true depth. Uses a discard, which the plan wanted to avoid. The skin is drawn so overlapping
  see-through parts come out in the right order.
- Numbers (test browser, defaults): sudden stop from a run, the body's surface swings 53 degrees (34 with one shared
  surface, 21 in the Standard fake); spin, the bowl rises about 8 at the wall; landing from a drop, about 11; standing
  still it settles to 0.
- Not checked yet: the frame rate on the user's iPhone (the test browser draws in software).
- Limits: a step where a limb's surface meets the body's during a hard stop; each container is still one flat surface
  (a bent arm fills as one); no stream is drawn through a joint; lowering the water amount drains the body first, so
  trapped water in the arms stays.
- Next for P1: the user's look on the iPhone; then the water in Mixmo (an inside test for Mixmo's bent tubes or
  straight closed tubes for the water pass, the body's acceleration from the engine, containers from the character's
  limb list, a "3D look" switch); later the water particles for rendering and Blender export.

## Make morphs editable (see the planner for its place)

- Morphs get their own sliders (timing, height, lean, part lengths), like loops have now.

---

# Part 2: Stages (how the code is being restructured)

## Stage 0: safety net (done)

- Keep the full Playwright test.
- Add "golden frames": record the exact pose of each character at set frames in every mode, and compare
  after every refactor.

## Stage 1: characters as data (mostly done: registry, sergal shape as data, whole-character save/load)

- A character definition format (JSON):
  - body: segments, lengths, thickness;
  - limbs: attachment point, role (leg / arm / neck / tail), 180° flip, length;
  - skins and colours;
  - gaits (slider values per mode);
  - morphs (parts, timing, which are allowed).
- Rewrite the sergal and the robot as two definition files. A new character is a new file, not new code.
- 2026-11-09: the regular sergal was added as a registry entry (`sergal2`): his own two hips (`LEGS2`), settings
  (`DEF2`), modes and slider list, reusing the sergal builder through `buildSergal2`, which tells `buildRig` to draw
  one head, the upper arms and one centred tail. It still took a few lines of code (the builder picks his leg list;
  the rewind and save code know his legs), so "a new file, not new code" isn't reached yet.

## Stage 2: one generic rig (in progress)

Shared so far (both characters call the same code):
- footstep planner (`planFootstep`), two-angle leg solver (`solveLegIK`), bone-by-bone blending (`blendBones`), hip splay
  (`splayV`), turning to the heading (`faceHeading`);
- 2026-11-07: the body pipeline. `rigLean` (turn lift, slope and skid lean), `rigSway` (sway + banking), and the body
  height: `groundUnder` (ground under planted paws), `reachLimit` (crouch so a paw stays in reach), `bodyFloor`
  (body stays off the ground) and `rideHeight` (combines them with the thigh spring and ceiling hang). Golden frames:
  0 of 1,384 poses changed.

Still per character (they genuinely differ, and merging them would change the sergal's poses):
- leg solving (the robot's solver also turns and tilts the leg at the hip; the sergal's works in a fixed plane);
- toe on the ground (robot tips the toe up; sergal clamps it);
- floor guard (robot only), and all drawing (body, limbs, heads, tails, skins).
Plan: share these as they are rebuilt for the 3D look and the centaur; the centaur is the first character built
mostly from the shared pieces.

## Stage 3: engine separate from the editor

- `create(character)` → `update(time, input)` → `getPose()`, with no UI inside.
- Owns position, heading, gait blending, footstep planning, springs and morphs.

## Stage 4: renderer as a swappable layer (three.js) - STARTED 2026-11-07

Decided (user, 2026-11-13): WebGPU where the browser has it (PC / Mac testing), WebGL as the fallback, and a switch
to run WebGL on a PC. Shelved the same night (user): WebGL stays for now. three.js's `WebGPURenderer` doesn't run `ShaderMaterial` / GLSL or `onBeforeCompile` patches
(Mixmo's `tubeMat` is one), so it means porting the custom shaders to TSL. Starts in the Pooltoy Water Lab (P2-w,
`pooltoy-deflate-plan.md`); Mixmo afterwards.

Done: three.js renderer next to the built-in one, switch "Renderer: 3D (three.js) / Built-in" at the end of the editor
(default three.js, choice remembered). Loaded from jsDelivr (three@0.170.0 ES module, dynamic import); if it can't load,
an in-page message says so and the built-in renderer keeps drawing. It draws the same `prims` list (tubes as tapered
cylinders + spheres, balls, box-skin panels, shadows, ground/ceiling grids) with toon shading and back-face outlines,
using the same camera (yaw, pitch, zoom, pan) as the canvas, so poses and tests are unchanged. Code: `R3`, `r3load`,
`r3init`, `r3render` near the end of the script. Outlines only show on outer edges (not around every overlapping part).
2026-11-07, "3D look" panel (shown when the renderer is three.js, choices remembered; drawing only, never poses):
- Style: Cartoon (toon shading) / Soft (matte). Outlines: on / off.
- Limbs: Smooth (tubes that join end to end inside one part are swept as one curved tube through the joints, short
  tangents so bones stay straight and joints round off: `r3sweep`) / Capsules (separate pieces, as before).
- Shadows: Real (sun casts shadows onto the ground, also on hills) / Soft spots (the old blobs).
- Ground: Solid (a disc that follows the terrain) / Grid only (invisible ground that still catches real shadows).
Not done: sculpted per-part shapes; those come from the user's own sculpt / GLB import (Stage 7).
Next: see "Plan at a glance" at the top (geometry built once, then fur).

Notes from before:

Why: the current renderer is hand-made 3D on a 2D canvas. It draws flat capsules, circles and boxes and sorts whole
parts back to front by an estimated depth (with "sticky" ordering for near-equal depths to stop flicker).
- Pros: one small file, no download, instant and offline, works in the Claude preview and on w3schools; easy cartoon look.
- Cons: parts that overlap or sit inside each other can draw in the wrong order (e.g. the sergal's pale jaw needed a
  hand-made fix, `underOf`); no real lighting, shading or transparency; every new shape needs its own drawing and sort code.

Plan:
- The engine produces a pose; the canvas renderer and a three.js renderer both read the same pose.
- First step: draw the robot and the sergal with three.js alongside the current renderer, with a switch to flip between
  them. Poses and tests stay the same, so the two can be compared side by side.
- three.js gives per-pixel depth (no draw-order bugs), lighting, transparency (needed for the pooltoy water) and GLB
  import / export (Stages 6-7).
- Check first: three.js loads from a CDN link inside the single HTML file; fine on w3schools, but test the Claude app
  preview on iPhone before committing.
- Keep the cartoon look (outlines, flat colours) as a three.js material/outline option.

## Stage 5: editor built from the definition

- Sliders generated from the character file.
- Save / load whole characters as text (copy and paste), and as files on w3schools.

## Stage 6: export (Mixamo-style)

- Bake loops and morphs into keyframes and export a GLB with the skeleton and animation clips.
  - Loops become looping clips; morphs become one-shot clips.
- Targets: three.js first; Unreal and Godot later (affects bone naming, axes, scale and frame rate,
  so keep the exporter's settings per engine).
- The built-in characters (sergal, robot and its skins) live in the app, so they export too:
  skeleton + animations, and their meshes.

## Stage 7: import and retarget

- Import a rigged GLB.
- List its bone chains, guess roles from names and positions, and let the user assign or fix each chain
  (leg, arm, neck, tail).
- Different bone counts: solve each chain so its tip reaches the planned target, spreading the bend
  along the chain; spread spine bend across however many spine bones the model has.
- Extra chains: rest pose, or spring "dangle" like a tail.
- Missing limbs: grey out gaits that need more legs than the model has.
- Both rigged and non-rigged models must be supported:
  - rigged GLB: map its bone chains to roles (above);
  - non-rigged mesh: auto-rig it first. Mark key points (hips, shoulders, each limb tip, heads, tails),
    build a skeleton from the character definition, then weight the mesh to it. Harder than retargeting,
    so it comes after rigged import works.

## Stage 8: game controls

- Player speed and direction pick the gait; actions fire morphs
  (for example, reversing while running triggers the skid 180).
- Status 2026-11-09: G-a to G-c done (Game track); G-d (terrain, rivers, ceiling) shelved.

## Stage 9: three.js prototype

- Terrain, a follow camera, and characters driven by the controls: the first playable piece of the game.

---

# Part 3: Rules and decisions

## Robot rules (must never be broken)

- Bones never squash or stretch beyond the "Bone stretch allowed" slider (default 0%).
  - Limbs are blended bone by bone (direction turns, length kept), never by averaging joint positions.
  - Splay turns the leg at the hip; a toe kept off the ground tips up instead of stretching.
  - Exempt: the kangaroo's curled tail, and any limb while it swaps places with that tail.
  - The sergal is not covered by this rule.
- A planted paw never slides, including while spinning or turning.
- The ceiling respects gravity: the robot hangs, planted legs nearly straight, free limbs hanging down.

## Decided

- The sergal and the robot are two different skeletons. "One generic rig" means one shared builder that
  reads any skeleton description; it does not merge them.
- Moves belong to skeletons, not to one character: each skeleton description lists the moves it can do
  (for example, Ceiling is allowed for the robot now and for a future gecko skeleton).
- Planned future skeleton: gecko (wall and ceiling climbing).

- Imported models: both rigged and non-rigged.
- Engines: three.js now; Unreal and Godot later.
- Built-in models stay in the app and are exportable.
- Pooltoy water (user, 2026-11-12): the Researched version (effective gravity, springs, bowl), with each limb its own
  container and water passing through the joints. The Standard fake was removed from the lab the same day (user).
- Graphics (user, 2026-11-13): WebGPU where the browser has it, which is the PC / Mac testing side; WebGL as the
  fallback; a switch to run WebGL on a PC. Open: once the iPhone is on iOS 26 (which has WebGPU), WebGPU or WebGL
  there by default?

## Waiting for the go-ahead

- A realistic but still cartoony sergal with realistic hair. Not started; to be done when asked, in one of:
  - Blender (via Blender MCP), once the project moves there;
  - inside the app, as a new skin;
  - as its own standalone HTML file.

## Open questions

- Jump to the three.js prototype sooner, or tidy the structure first?
- Should the sergal get the robot's abilities (flips, limb roles), or keep each character's moves exclusive?
- Should old saved settings text keep loading after the data-format change?
- (Answered 2026-11-14: the lab moves into Mixmo now, in steps; see the merge plan.)

---


# Part 4: Handoff

## Handoff (files and tests; started 2026-10-03, updated 2026-11-14)

**For the next session (2026-11-14):** the pooltoy merge is at M3 (see "Plan at a glance"). Start by reading
`docs/mixmo-pooltoy-merge-plan.md` (sections 0-3 the plan, 8-11 what's built and how it was checked). Before changing the
pooltoy, run the tests below (they all pass on the files handed over). Neither artifact has been republished with the
merge yet.

Merged 2026-11-13 (user asked): `roadmap-pooltoy-fork.md`, the Pooltoy Water Lab session's copy of this file. Taken
from it: P2-b, the P3-0 GLB trial and its iPhone texture fix, the P2-c staged plan, the WebGPU decision (P2-w,
shelved), and the lab's test and code notes; the `blob:` texture problem is also listed under Known issues for
Mixmo's GLB importer. Everything else in it was already here, mostly in newer wording.

Files:

- `Mixmo.html`: the app (single file). Published as the Claude artifact "Mixmo" (2026-11-11):
  https://claude.ai/artifact/5EsTKhQTjt1cKm7gK9n1so. The artifact copy (`mixmo-artifact.html`) is `Mixmo.html` without
  the doctype/html/head/body wrapper tags (the artifact host adds its own) and with the title "Mixmo"; republish to
  that URL after changes.
- Older artifacts, kept on purpose as snapshots of how far the project has come (user, 2026-11-11): "Sergal Gait
  Workshop", 2026-10-02 (https://claude.ai/artifact/NsCZzDaLy68zyfCFdxYH5E); the earlier "Gait Workshop" link
  (https://claude.ai/artifact/FSxktjPPr1fGG5WYYUD9W8) isn't reachable from the user's current account.
- 2026-11-13: the user asked to publish to the "Gait Workshop" link (https://claude.ai/artifact/FSxktjPPr1fGG5WYYUD9W8),
  and it worked from this account; that link (public) now carries the current build with the Flip / handspring work.
  The "Mixmo" artifact (5EsTKhQTjt1cKm7gK9n1so) was not touched.
- `Mixmo_edit.html`: standalone keyframe sketcher for the robot body and 6 legs (user has edited it).
- `pooltoy-water-lab.html`: the Pooltoy Water Lab (P1), its own single-file app. Published as the Claude artifact
  "Pooltoy Water Lab" (2026-11-11, republished 2026-11-12): https://claude.ai/artifact/Gd4DTD2fktkdoWzAqxaAEx; published
  as the whole file, republish to that URL after changes. Since 2026-11-12 it has both Game mode and the Improved
  physics (merged); the artifact has not been republished with the merged file yet. Saved choices use keys starting
  `pwlab`. For tests,
  `window.LAB` exposes its state (`LAB.CO` = the containers) and `LAB.step(n)` (n steps of 1/240 s).
- `docs/pooltoy-water-research.md`: the pooltoy water plan, what was built and changed, results, limits, sources.
- `pooltoy-water-lab-with-textures.html`: retired 2026-11-12. It was the lab with the Improved physics and the two
  fixes, without Game mode; all of it is now in `pooltoy-water-lab.html`.
- `docs/pooltoy-deflate-research.md`: deflating research for P2 (2026-11-12): vinyl, air, water while crumpling, the build
  plan, the review of the Improved physics, sources.
- `pooltoy-deflate-plan.md`: the P2 build plan (steps P2-0 to P2-k), the user's decisions, and what is built so far
  with its checks.
- `lab.py`: the Pooltoy Water Lab's kept test, now in `mixmo-tests.zip`. `python3 lab.py pooltoy-water-lab.html`;
  30 to 60 seconds; needs no three.js. **Note (2026-11-14):** the copy that survived is the P2-a version (20 checks:
  no Flat checks and no `--glb`); the newer one (35 checks) was lost. It gained `--mixmo` (runs the block inside
  `Mixmo.html`). The GLB water checks live in `glb_check.py` meanwhile.
- `roadmap.md`: this file. `docs/roadmap-done.md`: what was done (the Done list and the dated log; split off 2026-11-14).
- `docs/mixmo-pooltoy-merge-plan.md`: the plan for moving the lab into Mixmo (M0 to M7, B), the user's decisions, and what is
  built so far with its checks.
- `pooltoy-glb-plan.md` (P3-a to P3-e, five open questions), `glb-texture-compat.md` (what loads where in the chat
  preview), `pooltoy-lab-handover.md` (the lab session's handover, 2026-11-14: what changed after P3-0, known bugs, the
  state the water carries from frame to frame, where the block's rules end and its drawers begin).
- `pt_sync.py`: copies the pooltoy block from `pooltoy-water-lab.html` into `Mixmo.html`; `--check` only checks.
- `mixmo-tests.zip`: every test in one file (see "Test scripts" below and the README.md inside). Carry these three
  between chats: `Mixmo.html`, `roadmap.md`, `mixmo-tests.zip`.

Test scripts (they load `Mixmo.html` by default; run against `python3 -m http.server 8765` from the project folder):

- `full.py`: every mode pair, turns, spin, ceiling, over, leaving six; forwards, backwards and scrubbing. Also runs the bone
  check (fails above 3%) and the planted-paw slide check (fails above 0.05). Must report 0 failures; prints the worst bone
  change and worst slide. This is the one to run after large code changes.
- When to test: only after large code changes or refactors, not after small fixes (each test run takes 30-60 seconds).
- `slide.py` / `bones.py`: older standalone versions of checks that are now inside full.py (not in the zip).
  A paw counts as planted only at rest height (below 3.25), so the paw starting to lift is not counted as a slide.
- `golden.py` / `golden2.py`: golden frames (470 and 944 poses). both re-recorded 2026-11-13 (later) for the hips-on-body fix
  and the leg solver keeping its best answer (golden 9 poses, golden2 19 + the three mid-Ceiling ones; all checked as
  better, see "hips stay on the body" in `docs/roadmap-done.md`). Before that golden2 re-recorded 2026-11-13 for the Ceiling stage 1
  fix (only its three mid-Ceiling poses changed). Before that: re-recorded 2026-11-11 after the merge (sergal Run
  retune; golden2's mid-rise pose). Before that: re-recorded 2026-10-03 after the floor guard (only change: robot sergal skin,
  2 segments, Walk on two, whose tail no longer sinks into the floor).
- `t/handspring.py` (2026-11-13): the Flip / handspring checks (see "Robot Flip" in `docs/roadmap-done.md`). full.py's Over check now
  expects every mode, run6 included, to end in its own animation.
- Keep the test scripts with the project files (an earlier set was lost when a session's scratch folder was cleared).
- Pooltoy tests (2026-11-14, all in `mixmo-tests.zip`, folder `pooltoy/`; three.js r170 from disk: `npm i three@0.170.0`,
  `THREE_DIR=node_modules/three`):
  - `lab.py pooltoy-water-lab.html --against toy_run.json` and `lab.py Mixmo.html --mixmo --against toy_run.json`:
    0 failures, and the Test run identical in the lab and inside Mixmo (difference 0, 417 pictures x 7 parts).
  - `glb_check.py pooltoy-water-lab.html model.glb [--against glbrun_<model>.json]`: the GLB water checks (stand-in for
    `lab.py --glb`), both models 0 failures. Needs `baller_fox_body.glb` / `female_sergal_body.glb` (not in the zip).
  - `glb-water-tests/glb_tests.py`: textures load normally and with the chat preview's limits faked.
  - `pt_mixmo.py Mixmo.html outdir [model.glb]`: the Pooltoy character live in Mixmo, 20 checks.
  - `shots.py lab.html Mixmo.html outdir`: fixed pictures to compare pixel for pixel (`m0-shots/` holds the
    baselines). Results 2026-11-14 on the handed-over files: all identical.
  - Mixmo's own: `full.py` 0 failures, goldens 470 / 944 unchanged, `rewind.py` 0 differ.
- The Pooltoy Water Lab's kept test is `lab.py` (2026-11-12): every test move with own limbs and with one shared
  surface, a hard shake, the Capsule, and the amounts (water and air constant, the slider pours once). Since
  2026-11-13 also the Capsule's Test run (for `--against`) and flattening (P2-b): 35 checks, 0 failures. With
  `--glb model.glb` (needs the internet for three.js) it also loads that model and checks its water (P3-0): 8 more.
- Picture checks for the lab (2026-11-13, no kept script yet): load the page with three.js, replace
  `requestAnimationFrame` with one that only stores the callback, press Pause, step with `LAB.step`, call the stored
  callback once, screenshot `#view`. Two copies of the lab drawn this way can be compared pixel for pixel. In the
  cloud test browser the jsDelivr download needs Playwright's `proxy` set to `$HTTPS_PROXY`, and
  `wait_for_function` needs `polling` set (its default waits on animation frames, which are switched off).

Artifact not republished (2026-11-11): the "Mixmo" artifact shows a build from before the merge and the planted rise.
The user said to hold publishing until they ask (2026-11-11). The link above couldn't be opened by the publishing
tool in that session; the older "Gait Workshop" link could (it is shared publicly, and kept as a snapshot).
`Mixmo.html` is the current build.

Test notes (2026-11-11, later the same day): jsDelivr was reachable from Claude's cloud workspace this time, so three.js
loaded in the test browser as it is. The project's test scripts weren't in that session at first; the user attached full.py, golden.py,
golden2.py, golden.json, golden2.json and rewind.py afterwards (slide.py / bones.py are merged into full.py). They are
now packed as one file, `mixmo-tests.zip` (5 MB; see its README.md): attach it with Mixmo.html and roadmap.md when
moving to a new chat. Golden baselines re-recorded 2026-11-11 after the merge (sergal Run retune, gripping rise).

Test notes (2026-11-11): jsDelivr is blocked in Claude's cloud workspace; tests there install three@0.170.0 with npm
and serve it in place of the jsDelivr URLs (Playwright route). With two models loaded, drawing in software is very
slow, so model tests pose the models without drawing (call `mdlPlace` instead of `render`). Build poses from `cur`,
not `P[mode]` directly: `bobWave` is filled in by the main loop and is missing otherwise (NaN body).

Results 2026-11-11 (merged file): full.py 0 failures, worst bone change 0.00%, worst planted-paw slide 0.036; golden
470 / 944 poses, 0 changed after re-recording; rewind.py clean.

Results 2026-10-03: full.py 0 failures; worst bone change 0.00%; worst planted-paw slide 0.036 (same worst slide
after the spin fix, 2026-11-08). full.py and the golden frames cover the three-legged sergal and the robot only.

Where things live in the code:

- Shared engine: `planFootstep`, `predictFoot` (has a spin branch that rotates round `SPIN.pz`), `solveLegIK`,
  `blendBones`, `splayV`, `faceHeading`, `smaxFloor`, `softMinAll`, `smin`.
- Robot: `buildRobot` — plan, body height (with `hang` on the ceiling), limbs (IK + hip yaw/roll), flip blends
  (ends/rise and the ceiling grab), then the bone rule (`BONETOL`, `BONEBAD`, `BONESHOW`), then drawing.
- Spin: `toggleSpin` / `turnStep` (`SPIN = {p0, h0, len, ts, pz, W}`, `SPINSTEP` sets how far a paw is carried per stride).
- Flips: `startFlip` (Drop swaps ends at the start), `flipStep` (Ceiling swaps ends on landing).
- Planted rise (2026-11-11): `startFlip` records it in `FLIP` (`nu`, paw spots `A`, knee directions `h`, the stool's
  centre `C`, timing `s0` / `s1` / `bt` / `T`); timing helpers `risePh`, `riseTau`, `riseK`, `riseS`, `riseZT`, constants
  `RZ_T` / `RZ_T0` / `RZ_T1`; `flipStep` moves him forward; in `buildRobot` the block "planted rise onto the front end"
  (`rzLeg`, `stool`, `swingBones`, `clearFloor`, step and hand-over times in `WIN`). `ROBCH`: the pose as drawn.
- Debug globals: `ROBFEET`, `SEGDBG`, `LASTMID`, `LASTHIPS`.
- Sergal: `buildRig` (grow / split / squash via `GROWE`, `SPLITE`, `HMERGE`); the regular sergal is `buildSergal2`
  around it, with `LEGS2` / `DEF2` / `META2`. Body presets (M3): `SERGAL2_PRESETS`, `PRESET2`, `setPreset2`,
  `withLegs2` (swaps the leg lengths `L1` / `L2` / `L3` and `TOE` in while he is built), `DEF2F` / `PS2F` (fox gait),
  `preset2Params`, `camAim2`. Models: `mdlBase` (scale from the preset), `mdlFootTip` (ball of the foot). Characters: the `CHARACTERS` registry, `charDef()`.
- Game: `gameInput`, `gameStep`, joystick `STICK` / `#stickZone`, robot forms `FORMS`. Mode tiers: `TIER`, `devUI`.
- Gripping rise (2026-11-11, the fallback rise): `riseLegPlan`, `riseGrip`, `riseTravel`, `riseAng`, `reachChain`
  (pass the real bone lengths when the chain has been nudged), `RISEDY` / `RISEW`.
- Planted drop (2026-11-11): `$("tF").onclick` sets `WALKOVER.pd`; `dropOn`, `DROP_G`, the coast in `walkoverStep`; in
  `buildRobot`: `restAt`, `DP` (targets `DP.T`, stool centre `DP.C`), `dropPlan`, and the height of a landing limb
  right after `P0`.
- Playback speed: `#rateSeg`, `PLAYRATE`. Hold-to-step: `holdStep`. Timings that wrap round the cycle: `PHASEK`.
- Pooltoy Water Lab (`pooltoy-water-lab.html`, not Mixmo): `buildToy` (parts with a container index `m`, openings
  `Po`), `stepBody` (moves and the acceleration the water feels), `swing` (one surface's spring), `waterStep`,
  `solve` / `volAt` (levels), `flows` (water through the joints), `levels` (once a frame), `r3init` / `draw` (the
  water and skin passes). Improved physics: `improved`, `DAMP0` / `depthF` (damping), `WV` / `waveStep` / `waveBump` /
  `waveFrame` (the wave grid and its texture), `TN` (balls per tube, counted once from the resting body). Amounts
  (P2-a): `DESC` (a body's containers, pour order, valves), `setContainers`, `measure` (real size of each part),
  `pour`, `amounts`, `ROOM` / `AIR` / `SPILL`; for tests `LAB.amounts()`. Flattening (P2-b): `DESC.*.flat` (which
  containers flatten), `flatWS` / `FLW` / `SMIN` (widening and thickness), `setFlat`, `flatMax` (the water holds him
  open), `fillMax`, `flatStep` (once a frame), `curRoom`, `sqz` and `FLX` / `FLZ` (his directions, from `pose`),
  `liftTable`; in the shaders `SQZ_GLSL` and `UNSQ_GLSL`; per-instance `fx` / `fz`. GLB model (P3-0): `glbLoad`,
  `glbBake` (rest pose, containers, the inside shape `inside` with skin points `X`, per-vertex `axp` / `ft` / `fe`),
  `glbMeshes` / `glbDraw` (`MESH_VS`, `MSKIN_FS`, `IN_ANY`, uniforms `GLBU`), `glbParts`, Mixmo's `MPRESETS` /
  `mdlRig` / `mdlGuess` / `boneKey`; `DESC.glb` is made at load; `GLBM` for tests. Game mode:
  `game`, `gameInput`, `gameStep`, `STICK` / `#stickZone`, `stickSpinStep`, `modeUI`.
- History: `hSnap` / `hRestore` / `hStep` / `hBranch`; `hLimbs()` lists every leg whose solver state is saved.
- Pooltoy in Mixmo (2026-11-14): the generated parts are marked `POOLTOY CSS / MARKUP / SCRIPT` (never edit them; edit
  the lab). In the lab the block is between `// POOLTOY BLOCK begin / end`; its `// LAB ONLY` parts (move buttons,
  camera, divider, Start fresh, Game mode, rig matcher) are left out of Mixmo. The block's host setting `H` (`prefix`,
  `ownLoop`, `flag`, `three`, `place`); for a host `LAB.tick` / `draw` / `show` / `testStart` / `testStop`. Mixmo's side:
  `PTH` (`L` the block, `on`, `place`), `ptMake`, `ptShow`, `ptUI`, `ptFollow` (Mixmo's `POS` / `HEAD` follow him),
  `ptMode` (his menu), `ptTurn`, `ptSpin`, `ptFlip`, `ptGameStep` (the lab's steering with Mixmo's input),
  `CHARACTERS.pooltoy`, `MODES_PT`, `PT_P`, `PT_ONCE`, `PT_SOLO`; `#ptPanel` / `#ptView` hold his panel and readout. The
  renderer has `stencil:true` for his skin.

Next up: see "Plan at a glance" at the top of this file.
