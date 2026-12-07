# Mixmo: what was done

The record of finished work, split off from `../roadmap.md` on 2026-11-14 (user asked), to keep track of what was built,
when, and in which files. The roadmap keeps what's next and how things work now.

Contents: Done (the short list); Log (finished work, dated, newest first).

---

## Done

- [x] Floats (2026-12-07): unicorn and flamingo swim rings, eyes, handles, air and leaks, the crumpled pile, god mode; and the
  particle water test in the lab (see the Log).
- [x] Pooltoy merge M0 to M3 (2026-11-14): the Pooltoy Water Lab's code in Mixmo as the Pooltoy character, drawn in
  Mixmo's scene and driven by its controls; `pt_sync.py` keeps it in step with the lab (see the Log).
- [x] Robot Flip button (2026-11-13): Over renamed Flip, taps queue (+N on the button), speedometer with a
  walkover / handspring threshold, front handspring for fast and lying animations (see the Log below).
- [x] Two characters (sergal, six-limbed robot), procedural gaits, mode blends, morphs (90/180/skid, Over, Ceiling,
  Rise, Spin), IK footstep planning, terrain, robot skins and segments.
- [x] Robot rules enforced: no squashed bones, no sliding paws, ceiling respects gravity.
- [x] Lying 4/5/6-leg runs with swap-ends and turn-round 180s; robot dog run.
- [x] Desktop support: side-by-side layout, Auto/Touch/Desktop switch, wheel zoom, pan, wheel over dropdowns.
- [x] Stage 0 safety net (full.py, golden frames, rewind.py). Stage 1 characters as data (mostly).
- [x] Stage 2 so far: shared footstep planner, leg solver, blending, body pipeline.
- [x] Stage 4 started: three.js renderer from jsDelivr, 3D look panel (style, outlines, smooth limbs, real shadows,
  ground).
- [x] Sergal life cycle: grow the third leg, split the neck, pull apart; cycle order; inner-arm options; second idle;
  hidden ungrown leg and live drag readout (2026-11-08).
- [x] Scrubber shows 10 s on a phone, up to 30 s on desktop; exact step back/forward (2026-11-08).
- [x] Playback speed 1x / 1/2 / 1/4; step buttons keep stepping while held; sergal (OC) Run heads retuned; leg and arm
  timings blend the short way round the cycle (2026-11-11; see "Merge of two 2026-11-11 sessions").
- [x] Rewind by replay (last 30 s, scrubber over history); keeps the chosen animation on iPhone (2026-11-08).
- [x] Haptic tick on every button tap (iPhone label trick, Android vibrate); Haptic Lab. See "Haptic feedback" in the Log below.
- [x] Spin off winds down to the next 90° direction instead of stopping at an odd angle (2026-11-08).
- [x] Mode switch: Game / Animation player / Dev (started as a Dev on/off switch); advanced settings only in Dev
  (2026-11-08).
- [x] Game G-a to G-c (2026-11-08): steering with WASD (run), Shift or the arrows (walk); on a phone, drag in the
  left half of the view for a joystick, circle it to spin, flick it back for a 180; robot forms (walk, in-between
  dinosaur / kangaroo on Ctrl, run) and a T-pose emote; status line, timeline, pause / step and arrow-key stepping
  when paused.
- [x] C1 Regular sergal, first version (2026-11-09).
- [x] M1 GLB importer: load, show and read the rig; Baller Fox and Female sergal presets (2026-11-09).
- [x] Several imported models at once, each with its own settings (2026-11-09).
- [x] Fix: the small Timing chart above the gait sliders stopped updating after a character or animation switch (the
  slider panel is rebuilt, and the app kept drawing on the old chart). Found and fixed 2026-11-09.
- [x] M2 Imported models copy his moves: Statue / Copies his moves, in his place or beside him as a dance partner
  (2026-11-09).
- [x] M3 Fox preset: Body preset Sergal / Fox on the regular sergal, leg lengths per preset (2026-11-11).
- [x] Robot, Over: planted drop. The red legs come straight down onto their stool spots and stay; no more six-leg gait
  before the rise (2026-11-11).
- [x] Robot, rise onto the front end (Over, and leaving all six onto the front end) rebuilt as a planted move: front
  paws step into a stool and stay put, back legs push off and then become the arms; always 1.4 s (2026-11-11).
- [x] Leg solver: the settings copy in `relStill` is made once per frame instead of ~60 times per leg (2026-11-10).
- [x] Power saving switch (2D and 3D) and a cheaper gait chart / status line (2026-11-08).
- [x] 2D debug picker "What's hiding it?" and camera readout; "3D debug, camera edition" (2026-11-08).
- [x] 2D renderer: robot box body sorted properly against hips, tail and legs (back face no longer covered) (2026-11-08).
- [x] "Start fresh" at the end of the editor: clears this app's saved settings and reloads as a first-time visit (2026-11-08).
- [x] 3D look switches no longer freeze playback: every shader is prepared in the background when three.js loads
  (2D keeps drawing until it's ready). Renderer switch now reads "3D (three.js) / 2D" (2026-11-08).
- [x] 3D tubes built once, bent on the graphics chip: 3D drawing about twice as fast (2026-11-08).
- [x] Fixes 2026-11-08: robot hip-turn pop, front legs stuck up in the dog run, gait chart redraw cost.
- [x] Three-legged sergal, Run (upright): new default leg timings from the user (tail leg 0.76, left 0.15, right
  0.51). Fix: leg and arm timings now blend the short way round the cycle when switching animations; before, walk or
  idle (tail leg 0) to run (0.76) ran the tail leg back through most of a step cycle (2026-11-11).
- [x] Three-legged sergal, Run (upright) heads (user's tuning at Happy, 2026-11-11): neck spread 22, head nod 2.5,
  heads glance 25 (were 28 / 6 / 3). Tired keeps its old values (22 / 6 / 1); the regular sergal's run (and its Fox
  preset) keeps 28 / 6 / 3.
- [x] Fix (user's iPhone screenshots, 2026-11-11): Over on the robot, while rising onto the red end, the red paws
  floated and flailed (rise frames ~13-31). Cause: the switch Run on all six -> Walk on three tilts the body back up
  over 22 frames while the rise turns him over in 53, so for the first ~20 frames he tipped back towards the black end
  and the red paws went up to 43 off the ground. Now the rise's turn (`riseAng` in `buildRobot`) makes up whatever
  the switch hasn't: the tilt you see goes smoothly from lying to standing on the red end. Measured: the lowest red
  paw stays within 7.5 of the ground through the rise (was 43). Poses outside the rise unchanged.
- [x] Over, rise: all three red legs carry him (user, 2026-11-11: in the rise only one red paw was on the ground,
  lifting the whole body while the other two stepped). Each red leg now follows a plan (`riseLegPlan`): steps onto
  the ground where it is (0-15% of the rise), holds that spot, steps in towards the middle of the body as he comes up
  (one leg after another, 42-62%), holds again, then steps off into the walk (80-100%). Steps are arcs; each leg is
  bent to reach its spot with bone lengths kept (`reachChain`, FABRIK); the robot is lowered as far as the gripping
  legs need (`RISEDY`); toes lie flat, pointing outwards; forward travel stops while they grip (`riseTravel` in
  `perCycle`). Spots are kept on `FLIP.prints`. Measured: gripping paws move at most 0.07 a frame; paw blocks sink at
  most ~4 (the known corner sink); no pop at the end. Tried first and dropped: one spot per leg for the whole rise
  (by the end the spots were so far from his standing hips that he had to be lowered 70, then popped up).
- [x] Fix (user, 2026-11-11: "press Over 3 times after a factory reset"): the 2nd and 3rd Over went wrong. (1) The
  legs to plant were picked by paw colour, but the colours swap with every Over, so the 2nd Over planted the end being
  lifted; now it is always his top end in the build frame (`L.end==="T"`). (2) A spot further from its hip than the
  leg reaches dragged his hips to the ground; spots are now kept within 90% of the leg's length (sideways). (3) A leg
  folded tight (hip almost over its paw: the neck limb) put a knee or hock up to 29 under the ground; joints below are
  now lifted just above it and the leg re-bent from there (or the bend flipped). Checked with three Overs in a row from
  a fresh start: nothing sinks more than the usual paw-corner ~2-3 at any point; poses outside Over unchanged.
  Noticed, not changed: in the drop onto all six, the raised neck / arms swing down fast (up to ~20 a frame).
- [x] P1 Pooltoy Water Lab, first version (2026-11-11): its own single-file app with a see-through pooltoy, two water
  versions on one toggle (Standard fake / Researched), the test moves as buttons, a "Test run", "Drag: shake him" and
  a readout. Drawn with a per-pixel cut instead of the planned vertex push. See the Pooltoys track (P1).
- [x] P1 Pooltoy Water Lab, each limb its own container (2026-11-12, user's review and idea): the user picked
  Researched; the body, head, arms, legs and tail each hold their own water with their own surface, and water passes
  through the joints only when it reaches them. See the Pooltoys track (P1).
- [x] P1 lab fixes in `pooltoy-water-lab-with-textures.html` (2026-11-12, found while reviewing the Improved physics):
  (1) about 6% of the water vanished for 1-4 frames on a hard landing (tubes were cut into balls by their squashed
  length; now counted once from the resting body: the total is constant through every move); (2) the wave pattern
  jumped when the surface tilted past about 64 degrees (the wave grid's directions are now carried along with the
  surface). Both now in `pooltoy-water-lab.html` too (merge below).
- [x] P2-0 and P2-a (2026-11-12): a kept test for the lab (`lab.py`); water and air as amounts in real litres,
  measured for any body; the Water slider pours once. See "P2: build plan and progress" in the Pooltoys track.
- [x] Lab: the Standard fake water and the "As before" physics removed (2026-11-12, user asked).
- [x] P2-b (2026-11-13): one part flattens. The Capsule gets a Flat slider: pressed front to back, widened so the
  skin keeps its length (up to 1.57x), the water holds him open and its level rises; Flat 0 is pixel-identical to
  before. See "P2: build plan and progress" in the Pooltoys track.
- [x] P1 lab files merged (2026-11-12, user asked): `pooltoy-water-lab.html` now has both Game mode (keys and
  joystick, from Mixmo) and the Improved physics with both fixes. `pooltoy-water-lab-with-textures.html` is no longer
  needed. Checked: Game mode test 51 checks, every test move settles flat, waves run in Game mode, the total amount of
  water stays at 100% through a drop and landing (the file before the fix dipped to 93.7%).

---

---

## Log (finished work, dated)

## Floats, leaks, crumpling and the particle test (2026-12-07)

All on `main` and published. Made in `pooltoy-water-lab.html`, copied into `Mixmo.html` with `pt_sync.py`; the particle test
is in the lab only.

- **Merged:** `pooltoy` and `pooltoy-transitions` (the look and animation when switching to the Pooltoy and back).
- **PF-1 Floats:** unicorn and flamingo rings with plesiosaur flippers, a sea lion push and glide, floors that change his
  speed (Smooth, Grass, Carpet, Rocks; carpet is the default). Hollow handles that fill; wings are the flamingo's choice.
- **Eyes:** flat, drawn by formulas from the user's sketches. Types Arch, Split, Gem, Slit, Sharp; Tired, Happy, Wow, Dizzy,
  Strain; highlights follow the light, cat pupils react to it; each float keeps its own settings. They show through his
  body from behind (slider). Defaults are the user's (unicorn eyes, see-through 0.15, dizzy spin 3).
- **PF-3a Air and leaks:** Firmness, overfilling (swell, shine, hissing seam), three sizes of hole, valve, drops and puddles,
  getting weaker and droopier, patch and refill. Off by default: leaks push him, sounds.
- **PF-3b Crumpling:** empty, he turns gradually into a cloth pile (start slider, seeded piles) or lies flat. God mode: full
  strength however empty, and the pile wriggles, inches along and can spin.
- **PW-1 Particle water test:** see "PW: a second water sim" in the roadmap for how it works and the iPhone's result.
- **Planned and written into the roadmap:** PF-3c (wearing and handling pooltoys) and PW (a second water sim).
- **Tests:** `floats.py`, `leaks.py`, `lab.py`, `particles.py` all pass. `pt_mixmo.py` has one failure from before this work
  (the 2D renderer's note).
- **Old copies, not updated:** the lab's Claude artifact (November), and the `pooltoy` branch's page at `/mixmo/pooltoy/`.
  The current lab: https://liangforstudy.github.io/mixmo/pooltoy-water-lab.html

## Pooltoy merge into Mixmo, M0 to M3 (2026-11-14)

The user decided to merge the Pooltoy Water Lab into Mixmo, keeping the lab as the test bench; the lab's other
session packed up and handed over (`pooltoy-lab-handover.md`). Plan and full record: `mixmo-pooltoy-merge-plan.md`.
- **M0, baselines:** every test on the handed-over files (all pass), fixed pictures to compare against; new
  `glb_check.py` (the GLB water checks) and `shots.py`. Found: the surviving `lab.py` is the P2-a version.
- **M1, the pooltoy block:** the lab's script marked as a block with a host setting, its controls / camera / Game mode /
  rig matcher as "LAB ONLY" parts; `pt_sync.py` copies it into Mixmo (scoped CSS, a template, `PT_make`) and refuses
  to overwrite hand edits. Readout "x 6 passes".
- **M2, one renderer:** the pooltoy drawn as a group in Mixmo's own scene with Mixmo's camera; Mixmo's renderer got a
  stencil buffer; the lab's loop split so Mixmo runs it.
- **M3, the Pooltoy character:** in the character menu; moves himself (the lab's moves) while Mixmo's camera, ground
  and models follow him; his menu (Stand, Walk, Run, Jump, Drop, Test run), turns, spin, flip, pause, speed and Game
  mode; models step out during his Test run; scrubbing greyed out for him; Start fresh clears `pwlab` keys.
- Checked: the lab unchanged (Test runs identical, pictures identical); Mixmo's own characters unchanged (full.py 0
  failures, goldens unchanged, rewind clean, pictures identical); the block inside Mixmo gives the lab's exact numbers;
  `pt_mixmo.py` 20 checks pass.

## Pooltoy lab: GLB textures, one part per triangle, surface trimmed to the skin (2026-11-13)

From the lab session's handover: GLB textures load in the chat preview (each picture decoded with
`createImageBitmap` from its bytes; findings in `glb-texture-compat.md`); one container per triangle, which fixed the
blended band across the thighs; the GLB water surface trimmed to the real skin by a front-wall pass (the mesh is now
drawn six times a picture). The P3 plan was written: `pooltoy-glb-plan.md`.

## Spin either way round (2026-11-13)

User: "there's only one spin animation per character, so if I spin the joystick the other way round, it can't".
- `SPIN.dir` (+1 / -1): heading, turn rate (`OMEGA`, which the footwork and banking use) and the squared-up stop
  (`stopH`: next quarter turn that way round) all follow it. `toggleSpin(now, dir)`: the Spin button keeps +1 (as
  before); circling the joystick passes the way it was circled (counter-clockwise on screen = +1, the way his heading
  follows the stick), and circling the other way while he winds down starts a new spin that way.
- Checked: robot Run on six / Walk / Dinosaur and both sergals, each way: mirror images (biggest step 14-28 either
  way, stops square); touch joystick circled each way in Game spins him that way and winds down when let go.
  golden 0 / golden2 0 changed; full.py 0 failures; rewind.py, t/handspring.py clean. Kept tests:
  `t/spin_both_ways.py`, `t/stick_spin.py`.

## Unchanged frames skipped always; Game runs like a dog; skid dip back or front (2026-11-13)

User: "skip unchanged frames all the time"; Run on fours like a dog as Game's default; the fix is better, and offer
"should the front legs dip, or the back legs".
- `frame()`: the Power saving check (`powerSig`: drawn parts, view, size, mode...) now always runs; an unchanged frame
  isn't redrawn. Added to the signature: camera height, position, heading, model count, on the ceiling, ceiling
  height; a model loading step (`mdlMsg`) and a 3D look change (`r3applyLook`) count as changes. Power saving now
  only adds the 30-a-second cap and soft shadow spots (its note says so). Paused in 3D on the test PC: 11 draws in
  5 s instead of every frame; while moving, every frame as before. Saved setups untouched.
- `FORMS.run` defaults to `run4dog` (a run style already picked is kept).
- Robot look, "When he skids into a 180° on 4, 5 or 6 legs, the legs that dip": Back legs (default, the fix) / Front
  legs (`SKIDEND`, `mixmoSkidEnd2`); both follow which end leads. The Dev compare switch is gone.
- golden 0 / golden2 0 changed; full.py 0 failures; rewind.py, t/handspring.py clean.

## Six-legged 180: knees, skid sink to compare; Float down removed; renames (2026-11-13)

User: fix the six-legged 180's dip into the floor; the skid sinks the same end every time instead of alternating;
remove Float down and its code; renames; then "compare your fix with the current bug first".
- Floor dip: in the skid the end behind him sinks low (to ~24) and a planted leg's knee went up to 6 into the ground
  (the floor guard skipped planted legs). New guard for planted legs: swing the knee and hock round the hip-to-paw line,
  the least turn that clears them (hip, paw and bone lengths unchanged). Now about 2 at worst (the usual block overlap
  near the paw). golden 0 / golden2 0 changed.
- Skid sink: the -26 skid lean is drawn in his own frame, so it always sank end B: on every other 180 (B leading) the
  end in front went down. The fix follows which end was leading. (Later the same day: the user picked the fix, see
  above.) At first a Dev compare switch: "when he skids into a 180°
  on 4, 5 or 6 legs, the end that sinks": Same end every time (now, default) / The end behind him (fix)
  (`SKIDEND`, `mixmoSkidEnd`). Comparison picture made (skid-compare.png).
- Float down removed (button, setting value, label); a saved "float" becomes the cat drop. Plain `startFlip("down")`
  stays as the shared base the cat drop and swing down build on (golden2 and full.py use it).
- Renames: "When in Dinosaur and Kangaroo mode, leaving the ceiling:", "When leaving the ceiling:".
- Phone heat (looked at, nothing changed yet): the loop draws every screen refresh forever, also paused and when nothing
  moves; the 3D view draws at pixel ratio up to 2 with antialiasing, real soft shadows (a second scene pass each frame)
  and outlines. JS per frame is small (2-6 ms on the test PC). Power saving (30 a second, skip unchanged frames, soft
  spots) is off by default.

## Mode toggle on top, robot title; lying runs roll or turn; Ceiling stage 4 (2026-11-13)

User: put Mode above Body preset and Robot look; the robot's title "The Curious Gait of a Six-Legged Robot"; lying runs
to and from the ceiling: "Both, with a toggle"; start stage 4.
- `#devRow` (Mode) now sits under the intro line, above Robot forms / Body preset / Robot look.
- Characters can carry a `title`; the robot's is "The Curious Gait of a Six-Legged Robot" (the sergals keep the old one).
- Robot look, "Runs on 4, 5 or 6 legs, to and from the ceiling": End over end (default, as before) / Roll belly-up
  (`CEILTURN`, `mixmoCeilTurn`; picked when the move starts, kept in `FLIP.roll`). Rolling: half a roll along his
  length (`rotZ` for the body), each limb taking over from the one beside it (`[0,2,1,3,5,4]`) instead of the other
  end, bones swinging about his length. Hips 11 throughout, body level; steps 17-44 a frame across Run on four, four
  like a dog, five at back, six, each way down.
- Stage 4:
  - Camera: follows how high his body really is (eased), so it rises with the jump, falls with the cat drop and follows
    a jump that can't reach (was a fixed timing from the old float). Up to 5 a frame.
  - Ceiling queue: pressed during a move (or a turn), the press waits its turn: three presses play up, down, up. The
    button shows "+n" (`CEILQ`, `ceilQStep` after the Flip queue).
  - Turns / spin pressed while he jumps for the ceiling or drops from it now wait and play once he has hold of it or
    has landed (`TURNQ`); turning mid-move pulled the hips off the body (up to 43 on six legs, 38 Walk, 29 Dinosaur).
    Turning and spinning while hanging already worked (hips 11).
  - Phone: not tested on a real phone here; the layout was checked at 360-390 wide.
- Known (older): the six-legged 180° (swap ends) dips a part up to 3.9 into flat ground (5 when right after a landing).
- golden 0 / golden2 0 changed; full.py 0 failures; rewind.py, t/handspring.py clean; rewind through both ways down,
  end over end and rolling, lands in the same place. Kept tests: `t/ceiling_stage4.py` (camera, queue),
  `t/ceiling_turns.py URL mode up|down|hang|floor tL|tR|tU|tS frame`.

## App tidy-up: Game by default, speedometer for Dev, Sergal (3 Legs) (2026-11-13)

User: rename "Sergal (OC)" to "Sergal (3 Legs)"; the speedometer is Dev-only; Game is now the default mode instead of
Animation player; the mode toggle goes above Terrain.
- Character name `Sergal (3 Legs)` (the picker reads `charDef().name`). Older log entries still say "Sergal (OC)".
- `#speedo` has class `dev` (hidden outside Dev); the Flip-speed slider stays, its note about the speedometer is Dev-only.
- `TIER` defaults to `game` (a mode already picked on that browser, `mixmoTier`, is kept).
- `#devRow` (Mode: Game / Animation player / Dev) and its note now sit just above the Terrain box.
- Tests: a fresh test browser would now start in Game, which hides the animation picker and steers him while playing,
  so every test page starts in Animation player (an init script sets `mixmoTier` to `anim` if unset; in rewind.py,
  full.py, golden.py, golden2.py and t/*.py). golden 0 / golden2 0 changed; full.py 0 failures; rewind.py and
  t/handspring.py clean.

## Robot Ceiling: hips stay on the body; drop jerks (2026-11-13)

User: float down stays as a third choice; "check the other ceiling and dropping animations (Dinosaur / Kangaroo and the
runs on 4, 5, 6 legs): a mismatch between the main body and the legs; the legs swap but the body didn't move with them".
Measured each limb's hip against the nearest end of the body, every frame (`t/ceiling_attach.py`; standing still it is 11):

- Lying runs (Run on four, four like a dog, five x3, six), Ceiling up and every way down: the body never turned; each
  hip slid along it to the other end, up to 53 away from the body (since the first ceiling build). Now he turns end
  over end, half a turn (going up the end that grabs first rises, coming down the front end goes down first), and the
  hips ride on the turning body (stage 1 had switched the turn off for lying runs).
- Upright modes (Walk, Run, Dinosaur, Kangaroo): the body did turn, but each hip was blended in a straight line to where
  its partner's hip ends up, so it left the body mid-move: up to 30 (stage 1), and 73 for the Dinosaur once stage 2's
  jump made the grabbing end's limbs move before the body. Now the hip rides on the body; in the jump the body turns with
  the end that grabs first (18-68%; the other end's limbs 42-92%).
- Dinosaur / Kangaroo drop: the body changes shape as the mode blends to the landing one, and the hips (blended straight
  from where they hung) drifted up to 16 off it: now kept on it.
- Jerks in the drops (both there before today): the Kangaroo's neck, no roll, flipped the other way round for one frame
  (45): the swing now stays nearest last frame's turn (`swingSag` and the Ceiling's own copy). Rolling drops: each bone
  now turns at a steady rate (`slerpBones`; the plain mix sped up through the middle: 45 on the Kangaroo's neck).
- The leg solver (`solveLegIK`) now keeps the best answer it found: with a paw nearly out of reach (the rolling drop
  onto all fours, about one drop in three) it ended with a front leg flipped straight up for one frame (55-130). This
  also changed a few walking poses, all for the better: golden 9 poses (Run on six / five-at-back on hills, a
  neck leg whose paw floated 38 up now lands; Kangaroo under 1); golden2 19 (the sergal gallop on hills at one
  heading: its miss went from 31.6 to 19.2).
- After: hips 11-16 from the body ends everywhere; biggest step a frame 15-34 for every way up and down in every mode
  tried, drops 22-28 (were up to 130); nothing below the usual ~1.2. golden and golden2 re-recorded (also the three
  mid-Ceiling poses, up to 2); full.py 0 failures; rewind.py and t/handspring.py clean.
- Kept tests: `t/ceiling_attach.py URL mode up|down cat|swing|float flip|four|six` and `t/ceiling_down.py` (now also
  takes the drop option and roll, and names the part that moved most).

## Robot Ceiling, stage 3: two ways down, every animation (2026-11-13)

User's decision: both a cat drop and a swing down. Kept the old float down as a third choice until the user says.

- Robot look, "Leaving the ceiling": Cat drop (default) / Swing down / Float down (as before). Saved as
  `mixmoCeilDown` (`CEILDOWN`). The Dinosaur / Kangaroo drop choice still wins when set; its "Flip over" button is now
  "Like the others" (follows this setting).
- Cat drop (`FLIP.cat`): he lets go at once and falls with gravity (height eased as 1 - (t/0.62)^2), turning over on the
  way (the ends trade jobs, legs swing over, body turns), legs ready by touchdown at 62% (`FALL_TF`); a landing kick to his
  body spring sized from the fall speed (`FLIP.vImp`).
- Swing down (`FLIP.jump` on a down): the jump and grab played backwards: the gripping end (`FLIP.ge`) holds while the
  body tips and the other end's limbs swing down, then lets go, he drops and lands at 85% with the landing kick.
- `startFlip("down")` without these flags is unchanged (full.py and golden2 use it), so the baselines stay valid.
- Checked: Walk on three, Run, Run on all six, Dinosaur, each way: no errors, nothing below the usual ~1.2 corner sink
  (one -2.1 frame in Walk swing down); biggest step a frame: cat 22-29, swing 31-44 (the last part of the fall), float
  17-21. Dinosaur / Kangaroo drops (four / six, roll or not) unchanged. Rewind through a cat drop and a swing down and
  forward again: same place. golden 470 / golden2 944, 0 changed; full.py 0 failures; rewind.py clean; t/handspring.py
  clean.
- New kept test: `t/ceiling_down.py URL mode cat|swing|float` (step size, floor dips, body height per frame).

## Robot Ceiling, stage 2: crouch, jump and grab; reach (2026-11-13)

User's decisions: up like a gecko (he jumps; the feet nearest the ceiling grab first); the ceiling can only be grabbed
within his jumping reach.

- Robot look: "Ceiling height" (150-600, default 295 = the old 175 + 1.2 x body length; until it is moved it follows the
  body length as before; `CEILH`, `mixmoCeilH`) and "Jump height" (20-300, default 160; `JUMPH`, `mixmoJumpH`).
  The ceiling height can only be changed while he's on the floor.
- The Ceiling button goes through `startCeil()`: reach = his higher end (`LASTMID` + half the body x |cos lean|) + a
  limb's length straight up + Jump height (`ceilReach`). Defaults: Walk on three reaches about 414, Run on all six 312.
  - In reach: `startFlip("up")` with `FLIP.jump`. A crouch (a kick down to his body spring, `SPR.v`), take-off at 15%,
    and he rises, slowing, to the hanging height by 55% (was a steady float over the whole move). The end nearest the
    ceiling (`FLIP.ge`: the top end, or the leading end when lying) reaches up and has its grip by about half way;
    the other end's limbs follow (42-92%) and the body tips into its hanging lean after (40-95%).
  - Out of reach: `FLIP.kind="jump"`: crouch, a jump of Jump height and back down (landing kick to the body spring),
    the end nearest the ceiling reaching straight up (`swingSag`); he lands in the animation he was in, and a message
    says how high the ceiling is and how far he reaches.
- `startFlip("up")` itself (used by full.py and golden2) is unchanged without `FLIP.jump`, so the baselines stay valid.
- Checked: Walk on three, Run, Run on all six, Dinosaur jump and grab: nothing below the usual ~1.2 corner sink, steps
  20-43 a frame at the fastest part of the jump; out of reach from Walk and Run on six: jumps (peak 422 / 329) and lands
  back, message shown. golden 470 / golden2 944, 0 changed; full.py 0 failures; rewind.py clean; t/handspring.py clean.
- Also 2026-11-13: the three.js warning "KHR_parallel_shader_compile extension not supported" (user's Pixel 6a, shown in
  the Claude app's file preview console): Mixmo now builds shaders with `compile` instead of `compileAsync` when the GPU
  lacks that feature (`R3.par`); same warm-up, no warning. Tested with the feature hidden: warning gone, 3D fine.
- New kept tests: `t/ceiling_ceilvis.py` (biggest visual step per frame), `t/ceiling_ceillow.py` (frames below the
  floor), `t/ceiling_fall.py` (the Dinosaur / Kangaroo drop).

## Robot Ceiling: Dinosaur / Kangaroo drop onto all fours or all six (2026-11-13)

User: an alternative to flipping over when the Dinosaur or the Kangaroo leaves the ceiling: just drop and land on all
fours or all six; then: an option to roll belly-down and one not to.

- Robot look, "Dinosaur and Kangaroo, leaving the ceiling": Flip over (as before, default) / Drop onto all fours (lands
  in Run on four like a dog: head and tail up) / Drop onto all six; "Dropping, roll belly-down: Yes / No". Saved as
  `mixmoCeilDrop`, `mixmoCeilRoll`. Only used when hanging in Dinosaur or Kangaroo; other animations flip over as before.
- `startFall(tgt, roll)` -> `FLIP.kind="fall"` (1.0 s, `FALL_T`; falling for the first 62%, `FALL_TF`, then landing).
  It records how he hung (`ROBCH`, relative to his middle `LASTMID`), switches to the landing animation at once (its
  usual blend), falls with gravity from his hanging height (`f = (t/FALL_TF)^2`), and on touchdown kicks his body
  spring down (`SPR.v`, `FLIP.vImp`) so the landing is absorbed. No ends swap. The camera eases down with him.
  - Roll: the body rolls half a turn along its length (`rotZ`) while falling. Hanging swapped left and right, so each
    limb starts from the other side's (`LR` [0,2,1,3,5,4]) and blends bone by bone into the landing pose.
  - No roll: hanging looks like his floor pose pitched forward by 180 - 2 x lean (front end down; the box body is the same
    top and bottom), so the body only tilts level the short way (`rotX`, `FLIP.a0`; 76 degrees for the dinosaur) and the
    front end stays in front. Each limb goes from where it hung to its own landing pose with `swingSag` (each bone swings
    in the front-to-back plane, way round fixed once): the legs that held the ceiling swing round to the underside.
    A first try reused the flip-over drop with gravity; its body swung up through vertical, which read as a flip.
  - The kangaroo's curled tail is exempt from the bone rule while it uncurls (as it always is).
  - Turns and Spin wait until he has landed. Scrubbing back past the moment he lets go puts him back on the ceiling.
- Checked: Dinosaur and Kangaroo, four and six, roll and no roll: each lands in the chosen run, nothing below the usual
  ~1.1 corner sink, no bone fixes, steps 24-33 a frame while falling (one 47 for the kangaroo's tail uncurling, no roll,
  six). Rewinding through a whole drop and back: same place, mode and ends. golden 470 / golden2 944, 0 changed (the
  default is still Flip over); full.py 0 failures; rewind.py clean; t/handspring.py clean.

## Robot Ceiling, stage 1: no snaps (2026-11-13)

User: "Next is the robot ceiling animation". Measured first: he floats straight up or down (no jump), the body keeps
its floor lean, and limbs blend towards their partner's mirrored pose. With a test that waits for each redraw (an
earlier version read stale frames and added 2-3 steps together) and measures what you see (nearest drawn point, so the
ends trading names doesn't count), the biggest step was 31-39 units mid-move, plus a snap on the first frame of the
Drop (Dinosaur, Kangaroo).

- Limbs: each bone now swings in his front-to-back plane (about the side-to-side axis), its sideways lean blended on
  its own; which way round is picked when the move starts (`FLIP.sns`) and kept. Before, the two directions were
  averaged, and where they point nearly opposite ways the halfway direction was ill-defined: a limb swung out sideways
  one frame and forwards the next.
- Body: hanging is the floor pose mirrored top to bottom, so a body leaning forward by L hangs leaning back by L. The
  body now tips steadily by -2L about his middle during the move, with the hips riding along (`tip`, `TB`); before it
  kept its floor lean and snapped through 104 degrees (Dinosaur) on the frame the ends swap. Lying runs are flat both
  ways and don't tip (tipping them made Run on all six tumble end over end).
- Drawing: past half way each limb is drawn as the part it takes over (`dRole`, `dW`), as in the rise.
- Floor: during the move the robot is lifted clear of the floor, allowing the usual ~1.2 corner sink (the tipping body
  first pushed a leg or the kangaroo's tail 6 into it near the landing).
- Result: every Ceiling move steps evenly, 15-23 units a step (the limbs' own swing), nothing below 1.2. Tests:
  golden.py 470 / 0 changed; golden2.py: the three mid-Ceiling poses (move|up|0.3, move|up|0.8, move|down|0.4) changed
  as intended and were **re-recorded 2026-11-13**; full.py 0 failures (bones 0.00%, slide 0.036); rewind.py clean;
  t/handspring.py clean.
- Still floating (no jump yet), and the camera rises with him: stages 2-4.

## Robot Flip: old Over (slow) / front handspring (fast) (2026-11-13)

User's report: on Run on all six, Over went to standing (Walk on three / Run) instead of flipping like a front
handspring, and nothing looked like a handspring. Planned and built in stages, each published and reviewed; the full
plan with every decision is the project doc `front-handspring-plan.md`.

- **Rename + queue:** the button reads **Flip** (aria label and tooltip say what it does). Tapping it while a flip or
  ceiling move plays queues another (shown as "Flip +2"); they play back to back (`FLIPQ`, `flipQStep`, cleared on a
  character change or a rewind branch).
- **Speedometer** (stage 0): bottom-right of the view, "Speed N u/s" (distance per cycle x cycles a second; exact while
  paused or rewound), a bar, and for the robot "Flip: walkover / handspring". Threshold slider in Robot look, default
  100, saved as `mixmoFlipV` (`groundSpeed`, `flipKind`, `FLIPV`, `speedoUI`). Measured: idle 0, walk 62, walk on two
  58, dinosaur 115, kangaroo 150, run 175, run on six 190.
- **Chooser** (stage 1, `startOver`): below the threshold and upright = the old Over (`WALKOVER`, planted drop + planted
  rise), which now goes back into the animation it started in (`WALKOVER.back = mode`, was "run" from run6). At or
  above it, or lying on 4-6 legs = the handspring. Refused on the ceiling, and while spinning ("Stop spinning first,
  then flip."); pressed during a turn it queues. Game mode leaves the animation alone while a Flip is playing or queued.
- **Tried and reverted (user):** a "front walkover" polish of the old Over (back legs going over one after another in a
  split) read as random flailing. The user prefers the old animation. Lesson kept for the handspring: the legs move
  together as one shape.
- **Front handspring** (`FLIP.kind="spring"`, stages A-D):
  - Timeline `HSP`: 0.9 s (Dinosaur and Kangaroo 1.4 s, user's request: `HSP.by`, `hspLen`, stored as `FLIP.TS`);
    parts hurdle / hands down / over the top / push-off / landing on the status line. Plays, steps, scrubs and rewinds.
  - Body: one half turn about his middle on smooth keyframes (`springAng`); cMid's path (`springPath`) runs in from his
    speed, pivots about the leading end held still at 0.82 x leg reach while the hands are down, then flies out at the
    same speed. Upright runs end standing on the hands, which hand over to the gait at the end. Lying runs (fix, user
    12:57: the red feet lifted at push-off, about frame 32, and the black feet came down too fast) no longer take a
    flight: the body keeps turning over the planted hands until the trailing feet land in front (push-off at 85%,
    `F.Pt`, turn 0.93 pi there), and the hands, now his back feet, hand over to the gait at 86-100%. The gait's own travel is paused during the move (`springTravel` in
    `advance`, only once the path is set up); the footstep planner keeps running speed, so landed paws don't slide.
  - Hands: the leading end's limbs plant in the tripod that end stands in afterwards (the partner legs' rest spots,
    `restAt`), not in a line, and stay put (drift 0.0). A limb whose partner isn't a standing leg lets go at push-off.
    Planted paws sit at 4.4. A hand is drawn as a paw, not a head.
  - Hind legs (user's review): push off like a dog's or a horse's: planted paws stay down while he tips forward, then
    all together kick back, tuck over the top, and open for the landing (`F.tp`, `springTuck`).
  - Drawing: past half way each limb is drawn as the part it's turning into (`dRole`, `dW`), and a head stays level,
    looking along his travel (`hFw`, `hUp`; user: the dino / kangaroo head looked down at the end).
  - Floor guard per limb (drawn frame): a limb that isn't fully planted swings up at the hip until it clears.
  - Turns and Spin pressed during a handspring are refused with a message (they swung him off his hands).
- **Checked:** all ten fast robot animations complete, land in their own animation with the ends swapped, no bone fixes,
  worst dip 1.5 (paw corners); reversed run6 (after a swap-ends 180) flips over the leading end; three queued
  handsprings; rewinding through a whole handspring and back lands exactly; planted paws 0.0 slide after landing.
  Project tests: golden.py 470 / golden2.py 944 poses, 0 changed (nothing re-recorded); full.py 0 failures (bones
  0.00%, slide 0.036) after updating its Over expectation (run6 now stays in run6); rewind.py clean; t/regress.py
  against the 2026-11-13 upload: only sergal/idle differs (it differs from itself too); t/check.py: every slow Over's
  rise numbers identical to before. New kept test: `t/handspring.py`.
- Two of my own bugs caught before publishing, both worth remembering: a comment inserted mid-line in `advance()`
  swallowed the POS update (planted paws slid 3.2 a frame in plain running; same trap as the old `r3applyLook` and
  rewind-check comments), and a local variable named `P` hid the global mode settings.
- Stage E (checks, 2026-11-13): three.js (jsDelivr reachable from the cloud workspace that day) with every skin
  (boxes, sergal, dinosaur, kangaroo) on Run on six, plus Dinosaur and Kangaroo in their own skins and Run with the
  sergal skin: no errors, no bone fixes, heads level on top at the end. Pose cost during a handspring about 1.1 ms a
  frame against 0.9 running (test browser). Imported models only copy the regular sergal, so the robot's Flip doesn't
  reach them. Not checked: the iPhone's frame rate.

## Haptic feedback (how it works; gathered here 2026-11-09)

A tick on every button tap: Android vibrates; iPhone Safari has no vibrate(), so the app uses a trick with an iOS
switch control. Found with the Haptic Lab (2026-11-08).

- Android: `navigator.vibrate(8)` on each button tap (12 ms at the hold-and-drag in the view).
- iPhone, the trick: Safari's `<input type=checkbox switch>` is a real iOS toggle switch, and toggling it plays the
  system haptic tick. The app keeps a hidden one (`#hapSw`, label `#hapLb`) and clicks its label from code on every
  button tap.
- Haptic Lab results (2026-11-08, iPhone Safari iOS 18.5; identical as artifact, local file and w3schools, so the frame
  is not the blocker): clicking the LABEL of an iOS switch (`<input type=checkbox switch>`) buzzes, even when the switch
  is invisible or off-screen, but only straight after a quick tap: in a click handler, or on pointerup/touchend of a
  tap. Clicking the switch input itself does nothing. Finger-down, during a hold, and lifting after a 0.35 s hold all
  give nothing. vibrate() doesn't exist on iPhone. So a hold gesture can never buzz on iPhone; tap-based controls can.
  Side effect to avoid: the label click focuses the hidden switch and scrolls the page to it; keep the switch
  position:fixed inside the viewport.
- Every button tap in Gait Workshop now ticks (2026-11-08): a capture-phase click listener clicks the label of a hidden,
  position:fixed iOS switch (`#hapLb`), then hands focus back; Android vibrates 8 ms instead. Sliders and dropdowns don't tick. No tick when the tap does nothing
  (`tapDoesNothing`: disabled, a reset button already at its default, or a choice that is already selected).
- Hold-and-drag in the view (split / squash the sergal): Android vibrates at the hold; iPhone can't tick there (tried
  the hidden switch at the hold and at release: no tick on device), so everyone gets a visual cue instead: the view's
  border flashes and stays highlighted while dragging.
- Rewind: the hidden switch and its label are ignored by the branch check. Before that, the tick's label click counted
  as "a change while rewound" and cut the history (iPhone: stepping back after choosing an animation forgot it).
- Opt out: a button with `data-nohaptic` gives no tick ("Add a .glb file", since the system file picker gives its own
  feedback; user, 2026-11-09).
- Limits: tested on iOS 18.5 (the user's iPhone, 2026-11-09). Older iOS versions without the switch control get no
  tick.
- Not new (web search, 2026-11-09): WebKit added the switch's haptic in Dec 2023 (shipped in iOS 18); the label-click
  trick has been used since late 2024 (Ionic feature request, the ios-haptics library, a web-haptics polyfill); WebKit
  bug 285120 (fixed Jan 2025) made it need a real tap, which is what the Haptic Lab found.
- Watch out: Apple reportedly patched the trick in iOS 26.5 (ios-haptics says it works on iOS 17.4 to 26.4): from
  26.5 only a finger tapping the switch itself ticks, so clicking the label from code goes quiet. Not checked on a
  device here. If the user moves to 26.5+: put an invisible switch over each button instead (native look, opacity 0,
  hit area clipped to the button's shape with clip-path), pass the tap on to the button; one tick per tap only.
  Reported working after the patch by project-fathom (github.com/m1ckc3s/project-fathom) and
  haptics.kushagragolash.dev. Keep `data-nohaptic` and the no-tick rules.
- Built 2026-11-09 (user: "do the invisible switch on button"), ready for iOS 26.5+ while still working on 18.x:
  on iPhone / iPad every button carries an invisible native switch laid over it (`.hapOv`, added by `hapAdd`; a
  watcher re-adds it to new buttons and to buttons whose text is replaced). The finger taps the switch, iOS ticks by
  itself and the click bubbles on to the button. Taps that would do nothing (a disabled button, a choice already
  chosen, a reset button at its default) go through the switch (pointer-events:none), so no tick; `data-nohaptic`
  buttons get no switch. The label click stays as the backup and is skipped when a switch was hit, so 18.x never
  ticks twice. Focus goes back to the button (keys keep working); the rewind check treats a switch as its button.
  Desktop and Android: no switches (Android keeps vibrate).
- Tested in an emulated iPhone 13: 154 of 155 buttons got a switch (the GLB picker opts out); play / pause, 90 turn,
  renderer, Mode, step back / forward and the model cards all work with the tap landing on the switch, and no tap
  used the backup as well; a choice already chosen got no switch hit; stepping back and forth doesn't cut the rewind
  history (a first version did: a code comment swallowed a line of the rewind check; fixed); arrow keys still step.
  The tick itself can only be checked on the user's iPhone.

## What the editor does (summary)

Done so far:

- Three characters: the three-legged sergal, the regular sergal (one head, two legs, two arms, one tail; 2026-11-09)
  and the six-limbed robot, each with their own modes.
- Procedural gaits (loops), mode blends, and morphs (90° / 180° / skid, Over, Ceiling, Rise). Spin is a toggled loop, not a morph.
- IK footstep planning, foothold search, thigh spring, head steadiness, terrain (hills, bumpy, steps).
- Robot skins (boxes, sergal, dinosaur, kangaroo), body segments, spine flex.
- Frame-by-frame stepping and scrubbing of loops and morphs, LOOP / MORPH status line, morph part markers.
  Step buttons keep stepping while held; playback speed 1x / 1/2 / 1/4 next to the status line (2026-11-11).
- Full Playwright test of every mode pair, turn and move, forwards and backwards.
- Robot rules enforced (see "Robot rules" below): no squashed bones, no sliding paws, ceiling respects gravity.
- Ceiling: the front (red-paw) end reaches up and grabs; the ends swap jobs, as in Over. Drop is the reverse.
- Robot lying flat on 4, 5 or 6 legs (run6, run5b, run5f, run4, run4dog, run5head): the 180 has two choices in Robot look.
  - Swap ends (default): he slows, stops and runs off with the other end leading (`DIR` = -1; `U6` turn). When moving fast
    (travel over 100) he skids first, sitting back on the rear end like the upright skid 180. The body never turns.
    A raised tail moves to the new back end during the turn (`LIMBSW`: tailUse and frontTail trade places), so run5b
    stays "back tail up". Takes a little longer for a longer body.
  - Swap ends, raised limbs stay put (variant, kept on purpose): same, but raised limbs stay at their own end, so it
    becomes a look-alike of the opposite 5-leg run (run5b turns into a run5f-style gait).
  - TEMPORARY (head-up modes run5head, run4dog, "Swap ends" option): a raised head can't move to the other end yet (only
    the front middle limb can be a neck), so once the ends have swapped the head is hidden (`headHide` in `buildRobot`);
    the raised neck stays. Swapping back shows it again. To be replaced by a proper method later (user will look into it).
    The "raised limbs stay put" variant still shows the head.
  - Turn round: the body swings round 180, slower than upright (1.8 cycles at body length 100, scaled by length 60-220%).
  - Leaving these modes while reversed eases back to forwards during the mode blend.
- Spin pivots round the middle of the body; long-bodied modes spin slower so planted paws can keep up.
- Robot legs turn and tilt at the hip (not only swing), so a planted paw stays put while the body turns.
- Interface switch (Auto / Touch / Desktop, remembered where storage works). Auto uses the main input: mouse or
  trackpad (`pointer: fine`) gives Desktop, a finger gives Touch. Desktop = compact controls, and on windows at least
  760px wide the 3D view sits left with the controls on the right (drag the divider; its position is kept separately
  for each layout). Touch = the original phone layout.
- Floor guard (robot): a lifted, tucked or half-planted limb that would dip into the ground swings up at the hip until
  it clears (a turn, so bone lengths are kept). Fixed the front middle limb clipping while blending into the lying modes,
  and the sergal-skin tail sinking 18-26 units into the floor in Walk on two. Planted paw blocks still sink about 2 units
  at the corners (the block is wider than the paw's height); not fixed yet.
- Spacebar always plays / pauses, even after clicking a button or dropdown (except while typing in a text box).
- Every slider has a reset button (faded at default, red once changed); Bone check reads On / Off.
- Desktop: the mouse wheel over a dropdown steps through its choices.
- Desktop 3D view: wheel (or trackpad pinch) zooms toward the mouse; right-drag, middle-drag or Shift+drag pans;
  left-drag orbits; double-click resets.
- Robot look panel: "Bone stretch allowed" slider (0-30%, default 0%) and a "Bone check" debug button.

## 2D debug picker (done 2026-11-08)

- User's idea: tap a shape in the 2D view to track it; while you move the camera, the app tells you what's drawn on
  top of it, so you know what's hiding it. For hunting draw-order bugs like the robot dog's back.
- Panel "2D debug: what's hiding it?" after 3D look (shown with the 2D renderer): Pick On / Off, Clear, and a live
  line, e.g. "Tracking: Body, box end face. Drawn 27 of 171; about 43% covered by: Back tail, box side face (20%);
  Right leg, box side face (6%)." Also says when the shape faces away (not drawn) or is gone (character/mode changed).
- How: every part is named as it's built (`PNAME` -> `nm` on each shape: "Left leg", "Body segment 2", "Neck and head
  A", "Tail 1" ...). The 2D renderer records the draw order (`DRAWN`). A tap (no drag) picks the topmost shape under
  the finger (`pickAt`); each frame `pickReport` finds it again, outlines it with a dashed red line, and tests sample
  points spread over it against every shape drawn later. Golden frames unaffected (they don't read names).
- The picker and other display-only switches (3D look, renderer, interface, Start fresh) no longer cut the rewind
  history when pressed while rewound.
- Camera readout (user's idea, 2026-11-08), in the 2D debug panel and in a new "3D debug, camera edition" panel
  (shown with the 3D renderer): yaw, pitch, zoom, pan; the point looked at; camera position relative to him and in
  the world; which way he faces; and which side he is seen from ("Seen from his back-right, from above"), checked
  against which legs/head are nearest the camera for both characters. 3D adds the field of view (`camReport`).

## 2D renderer: box body draw order (fix 2026-11-08)

- Bug (user's screenshots, robot dog seen from behind, low camera): the body's back face was hidden under the hips
  and tail roots. Cause: limbs are drawn whole, sorted by average depth; hips and tail start inside the body near its
  back end, so they counted as nearer and covered the back face (in 3D the face hides their roots).
- Fix (`render`): each box body segment is convex, so a piece on the outer side of one of the segment's visible faces
  can't be hidden by it. Pieces are placed just before the first segment (far to near) that would hide them, others
  after the body; limbs are still drawn whole within each slot. Body segments are marked with `bseg` in `buildRobot`.
  Box skin only; the sergal and the tube skins (sergal, dinosaur, kangaroo) sort as before. Checked against the 3D view
  (true depth) from behind, the side, above, below, upright, lying, 3 segments.

## Start fresh (2026-11-08)

- Fieldset at the end of the editor: "Reset to factory defaults", with an in-page "Sure?" (no browser dialogs).
  Removes only this app's keys (`mixmo*`, `tripod*`) from local and session storage, since on w3schools the storage
  is shared with the site, then reloads. Used to see the app as a first-time visitor (drawers, layout, choices).

## Sergal: grow, split the neck, pull apart (2026-11-07, before the centaur)

The life cycle (user's design): an ordinary two-legged sergal must grow a third leg before he can divide; dividing
starts at the neck and works down to the hips; the result is two two-legged sergals.
- "Grow the third leg" (0 = two-legged sergal, 1 = the usual three-legged one; idle only): the middle leg starts as a
  stubby tail behind him, lengthens (first half), then swings down and plants as a leg (second half). His second pair
  of arms and second tail grow in alongside it. A leg still growing doesn't hold the body up yet. (`GROW`/`GROWE`)
- "Squash the two heads into one" (`HMERGE`): in the cycle, the neck splits after the leg has grown.
- "Pull apart into two sergals" (idle only, needs the leg fully grown): unzips from the neck down: heads, shoulders and
  arms separate first (`SPLt`), hips, legs and tails last (`SPLb`). Each half keeps its outer leg; a copy of the middle
  leg swings round to become its inner leg; the upper arm stays outside, the lower arm moves to the inner side.
- Cycle order switch: "Head splits first" (default: neck 0-0.3, grow 0.3-1.3, unzip 1.3-2) or "Leg grows first"
  (grow 0-1, neck 1-1.3, unzip 1.3-2). `CYCORDER`, remembered.
- Holding in the view no longer selects text or shows the iOS magnifier. Haptics at the hold: Android only; everyone
  gets a visual cue (the view's border flashes and stays highlighted while dragging). See "Haptic feedback".
- In the view: press, hold, drag. On the body the drag runs the whole cycle as one value (`setCycle`, 0-2);
  right goes forward, left goes back. On the heads it only squashes the heads.
- Growth order from merged: the second tail grows first (`GT2`, first 35%), then the third leg (`GLEG`).
- "Inner arms when he divides" (`ARMOPT`, remembered): 1 Grow before (inner arms grow with the third leg, then move to
  the inner side as he splits); 2 Grow after (no inner arms until the two are fully apart, then they grow);
  3 Shoulder bridge (each half's inner arm reaches to the middle and joins the other's as they emerge; once apart it
  snaps and becomes one arm each). In 2 and 3 the bodies finish separating at 80% of the pull, the last 20% (`ARMT`)
  is for the inner arms. In 2 and 3 the merged sergal has only his two outer arms.
- Second idle, "Idle, third leg as a tail" (`idleTail`): same settings as Idle, but he stands on two legs and holds
  the third leg out behind as a full-length tail (`TAILE` eases it up/down when switching; the leg's own growth `GL`
  is capped at 0.5 = full tail). Pulling apart is off in this idle (the leg isn't planted). Growing and squashing work.
  Note: golden frames don't cover it yet (they build poses directly, without the easing).
- Everything eases back to the normal sergal outside the two idles.
- In a game: once fully split, the model would be swapped for two copies of an ordinary two-legged sergal.
  Next: make that two-legged sergal its own character (walk, run, idle, turns) so the split can hand over to it.
- Defaults draw exactly as before: golden frames unchanged.
- Fixes 2026-11-08 (user's notes):
  - "From a stubby tail" was not literal: an ungrown third leg is now completely hidden. It pops out as a small stub
    over the first 8% of its growth, lengthens as a tail, then swings down and plants.
  - Drag hint now reads "... Left: Merge them together!"
  - While dragging, the hint shows the current stage live ("Now: two heads, third leg growing out as a tail 15%"),
    because the new leg and second tail can be hidden behind him from some camera angles (`cycleStage`, `pullHint`).

## Merge of two 2026-11-11 sessions (2026-11-11)

The planted rise (below) was built on a copy of Mixmo.html from before another session's work. The user then sent
that session's newer copy, and the two were merged three ways (old copy as the base). That session left no roadmap
notes (user, 2026-11-11), so its work is written up here from its code and its test scripts' README:
- Playback speed: buttons 1x / 1/2 / 1/4 at the right of the status line (`#rateSeg`, `PLAYRATE`). Slow motion:
  everything moves at that rate (the frame's time step is multiplied). Not remembered, so a reload is always normal
  speed. A display switch: pressing it while rewound doesn't cut the history.
- Step buttons (back / forward, `holdStep`): a tap steps one frame; press and hold keeps stepping after 0.35 s, about
  14 frames a second. The release after a hold isn't another step. No text selection or iOS call-out on a long press.
- Sergal (OC) Run, the user's tuning (at Happy): neck spread 22, nod 2.5, glance 25 (`DEF.run`); Tired keeps the old
  values (`neck_t` 22, `headBob_t` 6, `headTurn_t` 1). The regular sergal keeps his old run head values (`DEF2.run`:
  neck 28, nod 6, glance 3).
- Timings blend the short way round: leg and arm timings are positions round the step cycle (0 and 1 are the same
  moment; `PHASEK` says which settings those are), so a switch such as walk 0 -> run 0.76 now steps back 0.24 instead
  of forward through most of a cycle (the tail leg whirled).
- Its rework of the rise, the "gripping rise" (user, 2026-11-11: one red leg was lifting the whole body while the
  others stepped): all three red paws hold the ground while he tips over onto them. Each steps onto the ground where
  it is (0-15%), holds, steps in towards the middle of the body one after another (about 42-62%), holds, then steps
  off into the walk (80-100%); his travel stops meanwhile (`riseLegPlan`, `riseGrip`, `riseTravel`); each leg bends to
  reach (`reachChain`), and the robot is lowered as far as the gripping legs need (`RISEDY` / `RISEW`). The body's
  tilt now goes smoothly from lying to standing (`riseAng`); before, the switch to standing tilted him up in about 22
  frames while the rise took 53, which first tipped him back and lifted the red paws about 40. The user's next
  screenshot (the three legs in a line, back legs flailing) was of this version; the planted rise answers it.

How the merge went:
- Four places clashed, all in the rise. Resolved by keeping both: the planted rise runs whenever it can (`FLIP.nu`),
  the gripping rise is what's left for the other cases (it replaced the old blended rise there). `perCycle` uses
  `riseK()` and `riseTravel()`; `riseTravel` returns 1 during a planted rise.
- Two bone-rule fixes in the gripping rise, found by full.py (it failed 14 checks on the newer copy by itself, bones up
  to 96% off during Over): the toe's direction was a plain mix of two directions, which shortened it (now kept at its
  length); and joints lifted off the ground were bent back using the lifted, wrong lengths (`reachChain` now takes the
  real lengths, `bl`). full.py steps the app its own way, so there Over uses the gripping rise; in the app it uses the
  planted rise.
- Not the models (user asked, 2026-11-11, whether the stretch was the long-legged GLB models and so intended): the
  failing bones were the robot's own red-end limbs during Over, with no model loaded. Models and the Fox preset have
  their own leg lengths and aren't part of the robot's bone check. Checked with the user's two GLBs (foxtest.js, the
  newer copy against the merged file): same heights, hip drops and leg stretch in every preset and animation (leg
  stretch never above 0.995 of full length).
- Tests on the merged file: full.py 0 failures (bones 0.00%, slide 0.036); rewind.py clean; the rise checks give the
  same numbers as before the merge; everything else is identical to the newer copy (3,690 poses; only the two frames
  touched by the bone fix differ). Golden frames re-recorded: the only changes were the sergal's Run (the retune, 10
  poses in golden, 20 in golden2) and golden2's one mid-rise pose (the gripping rise).
- Tests are now one file, `mixmo-tests.zip`: the Python tests and both .json baselines, `t/` (the rise checks) and
  `node-scripts/` (the other session's Node scripts).

## Over: planted drop (2026-11-11)

User's note (screenshot of "Over: dropping onto all six", frame 17/22): instead of the three red legs planting at once,
he cycles on to the next step of the gait, so the moment before the lift looks awkward. A different thing from the
bone bug in the merge above.

What it did: the drop was a plain switch to Run on all six, so for its 0.6 s he really ran: he travelled about 160
forward, every leg kept stepping, the red paws only reached the ground in the last tenth, and the rise then lifted
them again (8-12 up) to step 20-27 into the stool.

Now, from an upright animation (`WALKOVER.pd`, set when Over is pressed; `dropOn()`):
- He coasts to a stop instead of running: a third of what he'd travel at his speed (12 from Walk, 35 from Run, at most
  40), tied to the switch's progress (`DROP_G`, moved in `walkoverStep`), so it also runs backwards when stepping back.
  His own travel is off meanwhile (`perCycle`).
- Red limbs: each reaches straight for the spot it will hold during the rise (its place in the stool, worked out when
  the drop starts: `DP.C`, `restAt`), touches down as soon as his front end is low enough for the leg to reach
  (72-97% of the drop), and stays there. The rise starts from those spots, so its first part ("front paws step into a
  stool") no longer moves them; a paw already on its spot doesn't hop.
- Black paws: each takes one early step (first 46% of the drop, any paw in the air first) onto where it rests lying
  down, then stays. Tried and dropped: holding them where they stood (knees folded 7-10 into the ground as the hips
  came down) and stepping later (the leg solver jumped 30+ in a frame past half way).
- A limb still coming down never pulls the body down to it (it used to: planting it early dragged his hips to the
  ground). It gets no shadow spot until it is near the ground.
- After a planted drop the rise starts from standing still (`FLIP.ov`: no coasting-in part).
- Turn buttons and Spin wait during the drop too.
- Not used (old drop stays): Over from a lying run, on the ceiling, reversed, spinning, mid-turn, or when the pose
  isn't known as it starts (full.py's own stepping still gets the planted drop).

Checked (own scripts, `t/drop2.py`, `t/drop3.py`, `t/dshots.py`), Over from Walk on three, Idle, T-pose, Run, Walk on
two, Run tail up, Dinosaur, Kangaroo; hills and steps; sergal skin; 3 segments; two press moments:
- Red paws, once down: never lift again in the drop; hop at the start of the rise 0 (up to 2.4 when they touch down
  just after the drop ends; 6 on steps). Before: down at 90%+, then lifted 8-16 in the rise.
- Planted slide during the drop 0.00-0.05 (before 0.6-1.8). Nothing below the ground (lowest joint 3.2), except
  the Kangaroo (see Known issues). Bones: 0 off.
- The rise's own numbers unchanged (hills better: worst slide 2.2 -> 0.4).
- full.py 0 failures (bones 0.00%, slide 0.036); golden 470 / 944, 0 changed; rewind.py clean; rewinding through an
  Over: 260 frames each from Walk, Idle and Walk on two, all identical; every other animation identical to the file
  before this change (3,690 poses); the real page on desktop 3D, 2D and an emulated iPhone: no errors.

## Rise onto the front end, planted (2026-11-11)

User's notes (iPhone screenshot of "Over", rising, frame 7/22): the three legs he gets up on stand in a straight line,
make them a stool like the sergal (OC) at idle; the back legs flail, make them look like they help push him up, then
quickly turn into arms midway and go into the walking pose.

What the old rise did: a pure blend. Every limb eased into its opposite-end partner's pose while the whole body turned
half a turn round its middle, and the lot was shifted up or down so the lowest point touched the ground. Measured: no
paw was on the ground for most of it (paws 10-90 units up), and the standing end dipped to half height mid-way.

The new rise (used from the floor, going forwards, into any upright animation):
- He pivots over his front end. The front end stays where it is in the world and at standing height (it sinks 7 units
  mid-way); the back end swings up and over. His hips (the point the app tracks, `POS`) are moved forward as he pitches
  over (`flipStep`), so he ends up standing where his front paws were, not where his back end was.
- His own travel fades out over the first 22% (the front end coasts to a stop) and back in over the last 16%
  (`riseK`, used by `perCycle`), so the footstep planner and the pivot never fight.
- Front limbs (they become the legs): each paw steps, one at a time (left, right, then the middle one), from where it
  stood to its place in a stool under the front end. The stool is the set of footprints he stands on in the animation
  he is rising into (`stool`: that animation's splay and lean), about 55 wide and 28 deep for Walk on three; the
  sergal (OC) at idle is 49 by 24, the old line was 44 by 4-7. While a paw is in the air its knee swings round
  (outwards) to the way it points when standing. Then the paws don't move until the end.
- Back limbs (they become the arms and the neck): the back end first dips about 5 degrees (a crouch), then rises; the
  paws stay planted and the legs straighten (the push) until they are at full stretch and leave the ground, trailing
  behind. From 36% to 64% they swing round the back into the arm / neck pose (`swingBones`: a steady swing; the usual
  `blendBones` whipped through the middle because the two poses point opposite ways).
- At the end each front paw steps onto the walking footprint it will use (84-94%, 88-97%, 91-100%); the last frame
  equals the first frame of standing, as before. A middle limb that will be a raised tail (Walk on two, Dinosaur...)
  lifts off at 42% and swings into the tail pose.
- It always takes 1.4 s (`RZ_T`). Before, its length was "one cycle at the speed he had", and the cycle speed changes
  during the switch, so it took 1.15 s into Run, 2 s into Walk and 4.6 s into Idle. The move's length in cycles is now
  worked out from the two speeds and the blend time (`risePh`), and `riseTau` turns the cycle position back into time.
- Status line and scrubber markers: part 1/4 front paws step into a stool, 2/4 back legs push up, 3/4 back legs become
  arms, 4/4 settling.
- Drawing: mid-rise a limb is drawn as what it is turning into (`dRole`, `dW`: the head block / creature head appears
  when the neck is half-way round, held upright), and every paw near the ground gets its shadow in the right place
  (the old rise drew them where the paws were before the pitch-over).
- The legs use the app's own leg shape (`rzLeg`: the same fold as the leg solver), so bone lengths are exact.
- `ROBFEET` reports the paws as drawn during this rise (before, during a rise it reported the pose before the
  pitch-over). `ROBCH` is new: the pose as drawn, per limb [hip, knee, hock, paw, toe], read when a rise starts.
- The older rise (after the merge above: the gripping rise) is kept for the cases above (lying to lying, reversed, ceiling, spinning, mid-turn) and whenever the
  pose he is in isn't known at the moment it starts.
- Turn buttons and Spin are ignored while it plays (`startTurn`, `toggleSpin`): tried with them allowed, a 90 was fine
  but a 180 with a skid made a paw jump 158 units in one frame.

Checked (test browser, own scripts, 60 frames a second), for Over from Walk on three, Idle, T-pose, Run, Walk on two,
Run tail up, Dinosaur, Kangaroo; leaving all six onto the front end; hills and steps; sergal skin; long body with long
middle limbs; slow (2 s) blend:
- Bone check: 0 bones off in every frame (0% stretch allowed).
- Front paws between the two steps: 0.00 slide. Worst planted slide anywhere in the rise: 0.09-0.85 a frame, all in
  the last steps onto the walking footprints (old rise: 1.2).
- Nothing dips into the floor: lowest joint 1.8-3.2 (a planted paw sits at 3.2); the paw blocks' corners still sink
  about 2, as in every pose (known issue).
- Biggest limb move in one frame: 14-20 units (the swing into the arms); no jumps, also not on the frame the ends swap.
- Rewind: 260 recorded frames restored for each of three rises, all identical. Scrubbing the move back and forth: no
  errors, bones fine; the body can end up a few units off after big jumps (his travel is added up in big steps then).
- Everything else unchanged: 3,510 poses compared with the previous file (every animation of all three characters,
  switches, Flip, Ceiling up and down, the 180s, 90s, skid, spin, hills, the older rise), all identical.
- The real page, playing: desktop 3D, desktop 2D and an emulated iPhone 13, two Overs each, no errors.
- The project's tests, run later the same day once the user attached them: golden.py 470 poses, 0 changed; golden2.py
  944 poses, 0 changed (nothing re-recorded); full.py 0 failures, worst bone change 0.00%, worst planted-paw slide
  0.036; rewind.py 0 rewound poses differ for both characters, step back / forward, replay and branching fine.
  Note: full.py's slide check only covers straight lines and spins, so it doesn't measure the rise itself (numbers
  above are from the session's own scripts); golden2's "rise" pose uses the older, blended rise.

## Robot dog run (2026-11-08)

- Run on four like a dog: straighter legs (knee 40, hock 34, thigh 20), less splay (6) and a lower paw lift (24) than
  on six, so the planted legs are nearly straight and the swing no longer flips the shin out. Golden frames
  re-recorded for this (only robot run4dog changed). The other 4/5-leg runs still use the six-leg settings.
- Fix (2026-11-08): switching from an upright mode into the dog run left the front legs stuck in the air ("flapping"):
  the leg solver starts from last frame's angles and got trapped with the paw pointing up. Now, if a planted paw ends
  more than 6 units off its target, the solver retries from fresh starting poses and keeps the closest
  (`solveFrom`/`miss` in `buildRobot`). Golden frames unchanged.

## Robot hip-turn pop fix (2026-11-08)

- Bug (old, also in earlier versions): in every upright robot gait each leg turned further and further inward at the
  hip (31, 37, 46 deg) then flipped to 39 deg the other way in one step (a 22-27 unit jump; user saw it at frames
  10-13 of Run upright). Cause: the solver has two hip turns that aim the leg at its paw and always took the smaller;
  when they swapped, the leg snapped across.
- Fix (`buildRobot`, hip yaw): still the smaller turn, but when the answer swaps by more than ~20 deg while the leg is in
  the air, it glides there (max 0.12 rad per build) instead of snapping. Planted paws keep the exact answer so they
  never slide. Tried and rejected: always following last frame's solution (legs drifted to the 69 deg limit and planted
  paws slid in the 4/5-leg runs).
- Result: biggest joint move per 1/96 cycle 4-6 units in run, run tail up, walk on two, dinosaur (was 22-27).
  Walk on three still has one 10-unit step (was 23): its swap happens while the paw is planted.
- Tests: full.py 0 failures (slide 0.036), golden unchanged.

## Performance (2026-11-08)

- Profiled per frame (phone-size browser, no graphics chip, so 3D numbers are on the high side): 3D drawing 3-4 ms
  (65-80%), gait chart + status 0.4-0.8 ms, pose 0.15-0.5 ms, rewind record < 0.1 ms, restore 0.1-0.4 ms.
- Gait chart now cached (`drawGaitOn`: bars drawn once into an offscreen picture keyed on character, size and leg
  timings; each frame copies it and draws the playhead; skipped when folded away). Pixel-identical; about 0.1 ms/frame.
- Done 2026-11-08: 3D tubes are built once. Before, the three.js renderer rebuilt every tube (thousands of points) in
  JavaScript each frame and re-uploaded them. Now there is one tube segment (14 points round, 7 rings along) built at
  start-up; every bone is a copy (instance) of it. Each frame sends only each bone's two ends, end directions, ring
  frame, radii and colours (`r3seg`), and a small vertex-shader function (`tubeEval`, patched into the stock three.js
  materials with `tubeMat`) bends the segment into place. Smooth limbs (`r3chain`): neighbouring segments share their
  end points and directions (Hermite curve) and carry the ring frame along, so a limb is still one curved tube with no
  twist. Capsules: straight segments plus end balls, as before. The outline is the same segments drawn fatter with
  back faces; real shadows use a patched depth material. Same look in all 32 "3D look" combinations.
- Result (same profiler): 3D drawing sergal 3.2-4.3 → 1.4-1.7 ms/frame, robot 3.0 → 2.0-2.3 ms/frame. What's left
  per frame in JavaScript: the ground disc following the terrain, grid lines, balls, robot box-skin panels.
- Fix 2026-11-08: pressing a "3D look" switch froze playback for a moment: three.js built new shaders on the spot
  (15 across one round of toggles). Now `r3warm` prepares them all with `compileAsync` on two hidden copies of the
  scene (sun casting shadows or not) right after three.js loads; the 3D view takes over only once that's done, and
  2D keeps drawing until then. Left: turning Real shadows back on rebuilds two tiny shadow shaders (a small blip).
- Not a "skinned mesh" in the Blender sense yet (that comes with GLB import/export, Stages 6-7), but the same idea:
  the shape is built once and the bones move it.

## Spin stops square on (fix 2026-11-08)

- Bug (old, user's report): turning Spin off stopped him at whatever angle he'd reached. Now he keeps spinning until
  he faces the next of the four main directions (a multiple of 90° in the world), then stops there (`SPIN.stopH`,
  `spinEnd`). The button goes dark at once; pressing Spin again during the wind-down keeps spinning. A 90° / 180°
  turn button still stops a spin at once (`toggleSpin(true)`). Works with rewind (the stop point is in the snapshot).
- Follow-up (user broke it with quick taps of Spin / 90 / 180): a 90 / 180 turn pressed during a spin stopped the spin
  at an odd angle and then turned 90 / 180 from there. Now every 90 / 180 turn aims for a main direction (exact 90 /
  180 when already square; from an odd angle, the nearest main direction that way). Spin pressed while a turn is
  playing is ignored (it used to make him jump when the turn ended). Robot lying with "Swap ends": that 180 doesn't
  turn the body, so pressed during a spin it lets the spin wind down to a main direction first, then swaps
  (`SPIN.then`). Stress test: 40 random quick tap sequences, all ended square on.
- full.py's spin check updated to the new rule: after Spin off he must stop, square on, within 0-90° more turning,
  then hold still. full.py: 0 failures, worst slide 0.036.

## Player / Dev mode (2026-11-08)

Superseded the same day: the Off / On switch below became "Mode: Game / Animation player / Dev" (`mixmoTier`; see
"Three ways to use the app"). Below, "player mode" means today's Animation player and "Dev mode" means Dev.

- User's idea: players explore the animations; the advanced settings that customise legs and gaits are for the author.
  Switch "Dev mode: Off / On" near the bottom (above Start fresh), off by default, remembered (`mixmoDev`). Anything
  with class `dev` is hidden unless `<html>` has `devmode`.
- Player mode shows: character and animation menus, turn buttons, the 3D view (camera, hold-and-drag split/squash on
  the sergal), timeline (play, step, scrubber, rewind), mood (Tired-Happy), terrain type, height and spacing, Robot look
  (skins, shape, body sliders, colours, top limb, six-leg gait, 180 choice, leaving six legs), power saving, renderer,
  3D look, and at the bottom Interface, Dev mode and Start fresh.
- Dev only: "Switch: by frame/instant", bone stretch and Bone check, sergal Show parts (heads/arms/tails, cycle order,
  inner arms, grow/split/squash sliders), terrain tuning (lean, thigh spring, head steadiness, feet follow ground),
  where each leg joins, leg colours, footfall chart and blend time, Editing + the gait sliders, Save & load, 2D debug
  picker, 3D camera debug.
- Decided with the user: Robot look = player; Show parts = dev; mood, renderer and 3D look = player; Interface and
  Start fresh at the bottom of player mode. My call (flagged to the user): terrain's tuning sliders went to dev.
- Sergal editor: 109 visible controls in dev, 14 in player; robot 76 / 25.
- Follow-up 2026-11-08 (user's notes):
  - The dev-only sections are now gathered in one block, "Dev mode" (`#devArea`), directly above the Dev mode switch:
    Show parts, where each leg joins, leg colours, footfall chart + blend time, Editing + sliders, Save & load, 2D
    debug, 3D camera debug. Small dev items stay inside their own sections (bone stretch / Bone check in Robot look,
    terrain tuning in Terrain, "Switch: by frame" by the timeline).
  - Turning Dev mode on or off keeps the switch where it was on screen (finds whichever panel scrolls in the current
    layout, adjusts it, and again two frames later after the chart has set its height); the options open above it.
  - Gait chart not appearing after Dev on: the chart only learns it's visible a moment after the switch is pressed;
    paused or with Power saving on, nothing redrew it after that. Now the size watcher redraws the chart itself and
    counts as a change for Power saving; Dev mode also makes the chart re-check its size.

## Power saving (2026-11-08)

- User's idea: 2D as a power-saving mode for iPhone; also one for three.js. Switch "Power saving: Off / On" above
  Renderer (remembered, `mixmoPower`). Works with both renderers:
  - at most 30 frames a second (the loop skips every other screen refresh; motion uses the real time step);
  - no redraw while the picture would come out the same (`powerSig`: shapes rounded to a quarter unit, camera, size,
    renderer, any tap / key / drag / slider (`PDIRTY`)). Paused, it settles to 0 redraws within about a second;
    dragging the camera or moving a slider while paused still redraws;
  - (tried and reverted at the user's request: normal instead of double-sharp pixels; it made models blurry and
    pixelated, so the view always draws at full sharpness);
  - 3D: real shadows become soft spots while on (the saved 3D look is kept; no shader rebuild, they're prepared).
- Measured (2D): 60 → 30 redraws a second while playing; 60 → 0 while paused.
- Safari doesn't tell pages the battery level, so it's a manual switch.
- Found on the way: the gait chart asked the page for its width and visibility every frame, right after the status
  text changed, which forced a full page layout each time (twice: main and mini chart). Now remembered and updated by a
  ResizeObserver; the status line, frame label and scrubber only write when their text / value changes (`setText`).
  Gait chart + labels: about 0.24 → 0.02-0.06 ms a frame.
- Fix: pressing Power saving (or any 3D look switch) when three.js hadn't loaded threw an error (`r3applyLook` read
  the 3D materials before checking they exist).

## Rewind by replay (done 2026-11-08)

- Rewinding no longer simulates anything backwards: it restores frames that already played.
- Every played frame is saved as a full snapshot (`hSnap`/`hRestore`): mode, blend, phase, position, heading, turn /
  flip / spin / Over / swap-ends state, springs, head springs, leg-solver warm starts (`L.ik`, `L.yaw`), split / grow /
  squash amounts, settings in use (`cur`, `from`). Last 30 s kept (`HMAX` 1800 frames).
- Back / forward buttons (`hStep`) move about one gait frame (1/24 of a cycle) through the recording; forward at "now"
  simulates one new frame. The scrubber runs over the whole history (left = 30 s ago, right = now; label "-1.2s"/"now").
- Play while rewound replays the recording until "now", then carries on live.
- A real change while rewound (any editor control, animation, turn, pull/squash drag) cuts the history there and
  continues live from that frame (`hBranch`). Changing character clears the history.
- While paused nothing new is recorded (only the newest frame is refreshed).
- Fix found on the way: the main loop passed the live settings object to the builders, which adjust it in place (skid
  lean, turn lift); it now builds from a copy.
- Tests: `rewind.py` (rewound poses match what played within 0.05, step back/forward symmetry, replay reaches now,
  branching). `full.py` now scrubs moves through the engine (`morphNow().set` / `scrubTo`), since the on-screen scrubber
  is the history.
- Fix (iPhone): stepping back after choosing an animation forgot it (the haptic tick cut the history; see "Haptic
  feedback").
- Scrubber window sized to fit (user's idea, 2026-11-08): about 20 px per second of recording, so 10 s on a phone
  (scrubber ~210 px) up to the full 30 s on desktop (~690 px). The window ends at "now"; stepping or playing past either
  end slides it along, and it stays put while you scrub inside it (`scrubWin`, `SW0`, width from a ResizeObserver).
  Tooltip says how many seconds it covers. Scrubber step made finer (0.001).
- "Switch: by frame / instant" checked under the history rules (user asked, 2026-11-08): it still works. By frame:
  while paused, picking an animation waits, and each step forward moves the switch on (0 → 0.07 → 0.15 ...).
  Instant: the switch plays out by itself over the blend time, even while paused. Fixed: stepping back after stepping
  forward through a switch skipped its first frame (the moment it was picked); steps forward taken at "now" are now
  remembered too (`NOWSTEPS`), so stepping back retraces them exactly. Saved steps are forgotten when playing on,
  branching, clearing, or when old frames drop off the 30 s history.
- Step buttons now retrace exactly: each step back remembers where it came from (`HSTEPS`), so back 5 then forward
  5 always lands on the same frame (before, uneven spacing of saved frames could leave it one frame off).
- Fix: the robot hip-yaw glide reads each leg's previous yaw, so snapshots now store the leg-solver state from
  before the frame was built (`hPre`), keeping rewound robot poses exact.

---
