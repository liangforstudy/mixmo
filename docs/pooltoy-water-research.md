# Pooltoy water (P1): research, plan and lab (updated 2026-11-12)

Status: **lab built 2026-11-11, second version 2026-11-12, third version ("Improved" physics) later on 2026-11-12** as its own single-file app, "Pooltoy Water Lab" (`pooltoy-water-lab.html`, artifact https://claude.ai/artifact/Gd4DTD2fktkdoWzAqxaAEx). Not in Mixmo yet (section 8). Keeps the roadmap's decision (faked slosh, shown only inside the body). Goal from the user: water visibly slouches up and against the inside of the body when moving, on sudden stops and on a big drop; iPhone performance first, everything else faked.

User's review 2026-11-12: **Researched is the one** ("Researched one definitely"). Asked for the shared surface to go: each limb its own container, filling only when water could really get in. Built the same day (section 2c). Then asked for more realistic water physics on top of Researched, keeping iPhone performance: built as "Improved" (section 2d), with an "As before" switch. **Not yet seen by the user on the iPhone.**

`../roadmap.md` was updated on 2026-11-12 (P1 in progress, a "P1: Pooltoy Water Lab" section in the Pooltoys track). It does not mention the Improved physics yet.

## 0. Two versions, one toggle (decided 2026-11-11; built)
- **Standard fake**: the common game-dev version (section 1). The baseline.
- **Researched**: the effective-gravity version (section 2). The user's pick. Has a second switch, Physics: **Improved** (default) / **As before** (section 2d).
- Built as a separate single-file lab (the plan's fallback) rather than a toggle in Mixmo's "3D look" panel, because the water needs its own tube shader and a body that can jump, drop and flip. The choice is remembered.
- Both share the drawing (section 3) and the amount-keeping (section 4); only `waterStep(version, bodyState, dt) -> { normal, level, curvature }` differs.
- Readout: tilt, level, bowl height at the wall, tallest wave, acceleration (side / up, in g), the gravity the water feels, slosh rate, frames per second, how full each part is. Can be hidden. The title shows "RESEARCHED+" when Improved is on.
- Test moves: walk then sudden stop; fast turn and spin; jump and land; big drop; flip; standing still. "Test run" plays them all (40 s). "Drag: shake him" grabs him with a finger.

## 1. Standard fake (baseline; built)
- The usual Unity/Unreal bottle "wobble": per axis (world x, z) a wobble amount is pumped by the body's speed plus a small share of its turning rate, clamped to +-1, and fades (Recovery). Surface tilt = that amount x a sine wave in time x the biggest angle (0.5 rad). Made frame-rate independent.
- Always one shared flat surface. No acceleration physics, no wall-climb, no landing surge.
- Seen: wobbles the whole time he moves (walk up to 14 deg, run up to 23 deg) and fades after a stop with no spike at the stop.

## 2. Researched version (built)
### 2a. How a surface moves: effective gravity plus a spring
- A surface sits square to effective gravity = gravity minus the body's acceleration. Sideways acceleration a tilts it by tan(theta) = a / g.
- Vertical acceleration changes the weight: free fall = weightless, a hard landing = several g.
- The normal is driven toward that direction by an underdamped spring (damping ratio 0.18, slider 0.05 to 0.6). Acceleration: his middle's position differenced at 240 steps a second, smoothed over 35 ms, capped at 4 g.
- Spring pace from size (first sloshing mode of a tank): omega^2 = (pi g / L) tanh(pi h / L), L = wet length along the tilt, h = depth, g = the gravity felt right now.
### 2b. Climbing the walls (body)
- Spinning: paraboloid, height = omega^2 r^2 / (2 g); one `curvature` term, 0.3 s lag, centred on the middle of the surface, flat beyond 30 units out.
- Heave: a spring driven by vertical acceleration drives the same bowl term (not a level offset, which would break the constant amount). In the air the bowl turns slightly into a dome.
- Free fall: the surface is held where it was (extra damping while weightless), ripples turned up.
### 2c. Each limb its own container (2026-11-12, the user's idea)
Problem with one shared surface: a tilted surface in the body filled the forearms from nowhere, and limbs emptied or filled with no path for the water.
- Seven containers: body, neck + head (with ears), each arm, each leg, tail. Each has its own amount of water, its own level and its own surface spring (2a), paced by its own size, so small limbs slosh faster than the body. Only the body has the bowl (2b). A limb out from the middle is also flung outwards in a spin (acceleration omega^2 r added).
- Openings: one per limb, at its joint (shoulder, hip, neck base, tail root), radius = the limb's inner radius there. The joint ball belongs to the body.
- Flow through an opening, once a frame: on each side, how high the water stands above the opening's lowest edge (0 if that side is empty). Water runs from the higher side to the lower, speed = sqrt(2 g x height difference) with the gravity felt now (no weight, no flow), through only the part of the opening that is under water, never more than half way to levelling out in one frame (so it can't bounce), never more than the source has or the other side can take.
- What comes out of it without extra rules: legs and tail fill from the body and level with it (communicating vessels); arms stay empty until the body's water reaches the shoulders; upside down the legs drain through the body into the head, and the arms fill to the body's level; flipped back, **water that ran into the arms stays trapped there** (the hands are below the shoulders) until he is tipped again.
- Water amount slider: fills and empties through the body (as if by a valve on his belly), overflow goes to legs, tail, head, arms; from empty the low parts are filled first. Lowering it does not empty trapped water in the arms first.
- Toggle "Water in: Each limb its own / One shared" (Researched tuning) to compare with the first version, and a slider "Flow through the joints" (0 = sealed limbs).
- Drawing: every tube and ball carries its container's surface (normal, level, bowl, bowl centre) as per-part values, so the shader is unchanged apart from reading them per part.
- Cost: 7 small springs at 240 steps a second, 7 level solves a frame (each over 10 to 40 balls), 6 openings. No extra drawing passes.
### 2d. "Improved" physics (new 2026-11-12, on top of 2a to 2c; switch "Physics: Improved / As before")
What was unreal before: the surface was a rigid flat sheet (plus the bowl) that tilted as one piece, and every slosh, big or small, in a big or small part, died at the same rate.
1. **Real waves on the body's surface.** A height-field water sim (the standard game method for ponds: a grid of water columns, each with a height and a speed, obeying the wave equation) rides on top of the sheet. 32 x 32 cells of 2.5 units, in the plane of the surface, centred on the body container's middle (so it follows him instantly), stepped at 240 a second.
   - Wave speed from the same first-mode formula as 2a: c^2 = (g L / pi) tanh(pi h / L), with the gravity felt now. So waves slow when he is light and freeze when weightless. Capped for stability (c dt / dx <= 0.45).
   - Walls: every frame, each cell is tested against the body's balls at the surface's height; waves reflect off cells that are outside. So they bounce off the real cross-section (torso, hips, shoulders) at the current level.
   - What disturbs it: (a) minus 0.25 x the sheet's own acceleration (the tilt spring's angular acceleration x position), so sheet + grid together lag: the pile-up starts at the wall and a wave runs back across, as in real water, where the middle can't know about the wall until a wave arrives; (b) minus 0.35 x the landing bowl's acceleration x r^2: rings run in from the walls and meet in the middle; (c) water passing through a joint lifts or dips the surface above the joint (less the deeper the joint is).
   - Dying out: 2.4 a second for everything, plus a viscosity term that kills short waves first; extra while weightless. Heights limited to +-9.5.
   - The grid's mean is kept at zero, so the amount of water is untouched (section 4 unchanged).
   - Drawing: the grid goes to the graphics chip as one 32 x 32 texture, a byte each for height and the two slopes, smoothed between cells. The shader's surface height gets "- wave" added. On the far wall, the crossing of the line of sight is first found for the sheet lifted by the wave height at the wall (so the old exact formula still applies), then corrected twice using the wave height where it lands. Slopes light the surface. Body parts only (a per-part on/off value); limbs keep flat sheets.
   - Slider "Surface waves" (0 to 2; 0 = flat sheet).
2. **Damping like real water** (in `swing`). The Damping slider is now the ratio for the standing body at small swings; it is multiplied by:
   - size and depth: (R0 / R)^0.75 x depth factor, R = half the wet length, depth factor = 1 + 0.318 / sinh(1.84 h/R) x (1 + (1 - h/R) / cosh(1.84 h/R)) (the measured law for smooth tanks: NASA TN D-1367, Mikishev and Dorozhkin), relative to the standing body (R0 = 22.4, factor 1.07), kept between 0.6 and 3. An arm settles sooner than the body, a shallow puddle sooner still.
   - amplitude: x (1 + 0.6 x min(1, swing / 0.6 rad)): a big slosh breaks against the wall and loses energy, small ones linger. (1.2 was tried first; it cut the peak of a run-stop from 51 to 43 deg, too much.)
3. Not done, considered: water having momentum through the joints (it would overshoot and swing back between legs and body); each limb feeling its own swing (only spin is felt per limb); waves in the limbs; splashes.

## 3. How it is drawn (both versions) - changed from the plan
Plan was the Half-Life: Alyx trick (push every vertex above the surface onto it). Built instead: **a per-pixel cut**.
- Why (reasoned out, the vertex version was not built): a tube only has vertices on its wall, so a bowl can't show inside one tube; and when the surface is nearly square to a tube no ring is cut, so the surface would be a shallow cone that pops by one ring spacing as the level moves.
- An inner copy of the body (radius minus skin thickness 1.5): tubes with flat ends plus joint balls.
  - Front faces: pixels above the surface are thrown away; below, the wall darkens with depth, with a bright line at the water line.
  - Back faces (the far inside wall, seen through the cut): the pixel is moved in depth to where the line of sight crosses the surface and counts only if that point is inside this tube or ball. So the surface is a real sheet at the right depth, flat or bowl-shaped, lit. With Improved, also wavy (2d).
  - Tubes need flat ends (closed solids), or the surface has holes near joints.
  - Ripples only change how the surface catches the light.
- Cost: opaque water, one pass each for front and back faces, no extra render targets, no refraction. It does use a discard and writes depth per pixel on the back faces, which the plan wanted to avoid. Improved adds texture reads: 1 a pixel on front faces, 3 on back faces. Not measured on an iPhone yet.
- Works on any closed shape whose inside can be tested, not only tubes.
- Skin: far wall first, each pixel tinted once however many parts overlap (a stencil mark), flat colour; then the water; then the front wall, depth first and colour only where it is the nearest wall. Right order for overlapping see-through parts: a possible answer to the roadmap's transparent-overlap problem.
- The plan's exact ring formula (checked on 320,000 random rings), for reference: per ring, C = ring centre, r = water radius, hC = signed height of C above the plane, n = plane normal, (nr, b) = ring frame, nq = (n.nr, n.b), q = |nq|, e = nq/q, ep = perpendicular of e, w0 = -hC / q. Below the plane: leave. Whole ring above (w0 < -r): put it at C - hC n. Else xy' = (w0/r) e + (xy.ep) sqrt(1 - (w0/r)^2) ep.

## 4. Keeping the amount constant (built)
- The body as chains of balls along the bones. Volume below a surface = sum of ball caps. A level is solved with up to 3 Newton steps from last frame's level, halving as a fallback. Overlaps overcount, but smoothly and consistently.
- Separate containers: one solve per container for its own amount; the total is conserved exactly (checked: 0.4500 of full through every move, also with Improved).
- The same loop gives the surface's middle (the bowl's centre), the wet length L and the depth h.

## 5. iPhone budget
- Draw calls: 10 for the toy plus the ground; tubes and balls are built once and placed by the graphics chip. Improved adds none, and one 4 KB texture upload a frame.
- Improved on the processor: about 0.08 ms a frame more in the test browser (0.16 against 0.08 ms for all the water maths at 4 steps a frame).
- To check on the user's iPhone: frames per second (in the readout), Improved against As before. The test browser draws in software (3 to 20 fps, no difference between the two), which says nothing about a phone.

## 6. Limits to accept for now
- Surfaces of neighbouring containers meet at the joint ball with a step when their levels or tilts differ (seen through the skin at a hip or the tail root during a hard stop).
- Within one container the sheet is still one plane: the head with its ears, or a bent arm, fills as one. Only the body has waves.
- Flow is instant across an opening (no stream or pour is drawn), and water can't be seen running down inside a limb: the limb's level just rises.
- No splashes, no pouring out, no overturning waves (a height field can't). The lab's body is rigid with simple swings (no foot planting); a jump has no crouch first.
- Improved: the wave grid does not turn with him (water doesn't spin up with a smooth container at once, so this is about right); when he lies sideways mid-flip the body is longer than the grid (80 units) and the ends repeat the edge value; with several hard moves at once the water line can look choppy.

## 7. Results (test browser, defaults, water amount 0.45)
| Move | Researched, each limb its own | Researched, one shared | Standard fake |
|---|---|---|---|
| Standing | body 35%, legs 99%, tail 82%, arms and head 0% | arms 14% full from the shared level | as shared |
| Sudden stop from a run | body 53 deg swing; arms stay 0% | 34 deg; forearms fill | 21 deg |
| Spin | bowl +7.8 at the wall; tail flung out to 41% | bowl +7.8 | nothing |
| Jump / big drop | bowl about +11 at the wall on landing | +8.6 / +9.4 | nothing |
| Flip | legs drain to 0%, head 100%, arms 73% | level moves to the lower end | same |
| Flip back | arms keep 69% (trapped), body 30% | back as before | back as before |
| Standing still 6 s | 0.00 deg | 0.00 deg | 0.00 deg |

The body swings more on its own (53 deg against 34) because its own wet length is shorter than the whole toy's, so it sloshes faster and harder.

Improved against As before (each limb its own; one scripted run, 2026-11-12):
| Move | As before: biggest tilt | Improved: biggest tilt | Improved: tallest wave | Quiet again after (before / improved) |
|---|---|---|---|---|
| Sudden stop from a walk | 21.5 deg | 20.5 deg | 2.7 | 2.3 s / 2.3 s |
| Sudden stop from a run | 51.0 deg | 47.0 deg | 4.6 | 2.8 s / 2.7 s |
| Turn at a run | 39.7 deg | 37.2 deg | 2.8 | 1.6 s / 1.6 s |
| Spin, spin off | - | - | 2.2, 1.2 | - / 1.4 s, 2.3 s |
| Jump, big drop | - | - | 3.4, 3.0 | - / 2.6 s, 3.5 s |
| Flip, flip back | - | - | 3.1, 3.5 (water through the joints) | - / 2.1 s, 2.6 s |
| Standing still | 0.000 deg | 0.000 deg | 0.000 | stays flat |
Fills after the flip and flip back are unchanged (head 100%, arms 72% up; arms 69% trapped after).

## 8. Next
- User's look on the iPhone: frame rate (Improved against As before); whether the waves read well or are too much (Surface waves slider); whether trapped water in the arms and the steps at the joints read well; tuning (damping, slosh, wall climb, landing surge, flow).
- Ideas not built: draw the stream through an opening; smooth the step at joints; split long limbs at the elbow and knee; empty trapped limbs first when the amount is lowered; momentum through the joints; waves in limbs; each limb feeling its own swing.
- Then into Mixmo: an inside test for Mixmo's bent tubes (`tubeEval`) or straight closed tubes for the water pass, the body's acceleration from the engine, containers from the character's limb list, the toggle in "3D look".

## Handoff
- `pooltoy-water-lab.html`: the lab (three.js 0.170.0 from jsDelivr). Saved choices use keys starting `pwlab` (new: `phys` "new"/"old", `wave`). `window.LAB` exposes the state (`LAB.CO` = the containers, `LAB.WV` = the wave grid: `h`, `v`, `m` mask, `amp`, `on`) and `LAB.step(n)` (n steps of 1/240 s, then one frame's levels and wave mask; call it with 4 per frame in tests).
- In the code: `buildToy` (parts with a container index `m`, openings `Po`), `swing` (one surface's spring, with the damping law), `waterStep`, `solve` / `volAt` (levels), `flows` (openings), `levels` (once a frame), `waveStep` (240 a second) / `waveFrame` (mask, texture, once a frame) / `waveBump` (joints), `wav` in the water shaders.
- Tests (exported 2026-11-12 as `pooltoy-water-lab-export.zip`, folder `tests/`, before Improved): `test.py` loads the lab in Chrome through Playwright with three.js served from npm in place of jsDelivr, and runs one check script: `moves.py`, `limbs.py`, `ui.py`, `shake.py`, `shots_basic.py` / `shots_moves.py` / `shot_stop.py`. See `tests/README.txt`. The Improved checks (every move in both physics modes, amount kept, settles to zero, other modes still run, screenshots) were run the same way from Node but not saved to the export.

## Sources
- 80.lv, "Simulating liquids in a bottle with a shader": https://80.lv/articles/simulating-liquids-in-a-bottle-with-a-shader/
- UploadVR on Half-Life: Alyx liquid: https://uploadvr.com/alyx-liquid-shaders/
- Unity potion shader breakdown: https://d34kmbgkaszffl.cloudfront.net/blog/a-real-time-potion-shader-breakdown-in-unity
- Relative equilibrium of liquids (tilt, effective gravity, paraboloid): https://supertutor.ph/resources/exams/cele-civil-engineering/hydraulics-fluid-mechanics/relative-equilibrium-of-liquids/detailed-explanation/
- First sloshing frequency: https://arxiv.org/pdf/1307.6064
- Equivalent pendulum models: https://arxiv.org/pdf/1703.02017
- Mobile overdraw: https://kindatechnical.com/game-development/performance-optimization-for-mobile-gpus.html
- Height-field water (wave equation on a grid of columns): Kass and Miller, "Rapid, stable fluid dynamics for computer graphics": https://ohiostate.pressbooks.pub/app/uploads/sites/45/2017/09/kass-miller.pdf ; Matthias Mueller, "How to write a water simulator" (Ten Minute Physics): https://matthias-research.github.io/pages/tenMinutePhysics/20-heightFieldWater.pdf
- Slosh damping against size, depth, viscosity and amplitude (smooth cylindrical tanks): NASA TN D-1367: https://ntrs.nasa.gov/api/citations/19620004069/downloads/19620004069.pdf ; the Mikishev and Dorozhkin depth factor as quoted in Yang and Purandare: https://typeset.io/pdf/prediction-of-liquid-slosh-damping-using-a-high-resolution-5emmcr6xqj.pdf
