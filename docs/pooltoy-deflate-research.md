# Pooltoy deflating (P2): research, review of the water lab, and a build plan (2026-11-12)

> **Out of date in places (added 2026-12-04):** the "WebGL only" line (5b) is replaced by P2-w in
> `pooltoy-deflate-plan.md` (shelved); the "two lab files need merging" line (section 6) was done 2026-11-12; and
> 5b rule 6, "looks darker by itself", doesn't hold in the lab's drawing (plan, finding 4).

Status: **research only, nothing of the deflating is built yet.** Two small fixes were made to
`pooltoy-water-lab-with-textures.html` on the way (section 6). Companion to `pooltoy-water-research.md` (P1).

Question from the user: how should pooltoy plastic (vinyl / PVC film, as in the roadmap's Pooltoys track) behave when
it deflates (flat, crumpled), and what happens to water and air inside while it crumples, in a three.js game on an
iPhone. Check the "Improved" physics in the textured water lab against that, and change it if it has flaws.

Constraint from the user (2026-11-12): **the user's iPhone does not support WebGPU.** Everything below is WebGL, as the
lab is today.

How to read the numbers: "sourced" means it comes from a link in Sources. "My estimate" means I worked it out from
those sources with ordinary formulas; treat those as right to within a factor of about two, not as measurements.

---

## 1. The short version

1. **Vinyl folds, it doesn't shrink.** The skin keeps its area. A deflating part gets flatter and *wider*, and the
   spare skin goes into wrinkles and folds. A round tube pressed flat is 1.57 times as wide as it was thick (geometry).
2. **Deflating has two phases.** Firm to slack takes seconds and loses almost no size. Slack to flat does not happen by
   itself in any useful time: the air has to be pushed out (hugged, sat on, rolled up).
3. **Stiffness is the air pressure and nothing else.** A limb holds a load up to a limit set by pressure x radius
   cubed, then folds at one spot like a hinge. Thin limbs go first. It unfolds again when the load goes: no damage.
4. **Sealed air doesn't squash, it moves.** At toy pressures, air changes volume by only a few percent. Press one part
   and another bulges. So "air" is a volume that has to be somewhere, just like water, only weightless.
5. **Water is the heavy thing.** It sits at the lowest point, holds the skin round and tight below the water line all
   by itself, and leaves everything above it slack. With no air above it, there is no water line to see: the skin lies
   on the water and the whole thing wobbles like a waterbed.
6. **Folds pinch the passages.** A kinked joint traps air or water behind it, so one limb can stay puffy on a flat body
   until it is pressed and the kink pops open.
7. **For the game: fake the skin, keep the amounts honest.** No cloth simulation. Per body part: an amount of water, an
   amount of air, and how flat the part is. The water lab's maths and drawing survive a flattened part almost unchanged
   (section 5). Wrinkles are drawn as shading only.

---

## 2. The material: what vinyl film does

- **Thickness** (sourced): cheap novelty floats 0.15 to 0.22 mm, mid-range 0.25 to 0.35 mm, heavy rafts 0.5 mm.
- **Stiffness of the plastic** (sourced): soft PVC resists stretching with roughly 3 to 19 MPa; pool-liner vinyl must
  reach at least 6.5 MPa at double length and stretch to 4x before breaking. So it is not rubber, but not canvas either.
- **Weight** (sourced): 0.15 mm clear PVC weighs 172 g per square metre, so 0.25 mm is about 0.3 kg per square metre.
- **It stretches a little under pressure** (my estimate): a few percent at toy pressures. That small stretch is the
  only spring in the skin; it is why a firm toy feels bouncy and a slack one feels dead.
- **It is far too floppy to hold itself up** (my estimate): a flap of 0.25 mm vinyl bends under its own weight once it
  is longer than about 1.5 to 3 cm. So deflated vinyl lies in soft loops with fold radii of a centimetre or two. It
  drapes like heavy, limp cloth; it does not stand in sharp peaks like paper or foil.
- **Wrinkles are always there** (sourced): makers tell buyers to stop pumping when "most" wrinkles are gone and not to
  chase the rest, because a toy welded from flat sheets can't be perfectly smooth when round. A fully inflated toy has
  short puckers along its seams. A deflated one, if made of two flat sheets, lies nearly flat with *no* wrinkles.
  So wrinkles are worst in between: half-inflated.
- **Where wrinkles go** (sourced, the physics of thin sheets): a sheet that can't stretch gives way to squeezing by
  wrinkling, with the wrinkles running along the direction it is still pulled tight. Disney Research uses exactly
  this rule (tension field theory) to design parade balloons and foil balloons, and says the fine wrinkles themselves
  can't be simulated at interactive speed, only where they will be. That is the licence to fake them.
- **How big the wrinkles are** (my estimate from the standard wrinkle-size formula): about 3 cm apart on a firm arm at
  the inside of a bend; they merge into fewer, bigger folds (10 cm and up) as the pressure drops. Sourced: on a bent
  inflated tube the wrinkles get finer with more pressure, and after enough bending they give way to one kink.
- **Round parts wrinkle differently from tubes** (sourced): a dome pressed flat comes out mostly as a messy patch
  with a tidy rim, while saddle-shaped pieces wrinkle in tidy lines. For the game: tidy lines along limbs and at
  joints, messy crumple on the head and belly.
- **Other real habits** (general knowledge, not looked up): soft vinyl is slightly tacky, so two layers cling and peel
  apart late; with water between them they cling harder and look darker and clearer. It is stiffer when cold. A toy
  fresh out of its packet keeps a grid of fold lines for a while.

---

## 3. Air: pressure, stiffness, and how it gets out

- **Pressure is low** (sourced): makers describe inflatables as low pressure, high volume: "firm, but not hard". A
  towable tube is about 2 psi (14 kPa); a pool toy blown up by mouth is softer than that (my estimate: 1 to 3 kPa).
- **Stiffness comes only from pressure** (sourced, 1963 formula still in use for inflatable robots): an inflated tube
  starts to wrinkle on the squeezed side at a bending load of pi x pressure x radius cubed / 2, and folds like a hinge
  at twice that. The skin's material does not appear in the formula. The fold is reversible. Real tubes fold up to
  about 45% earlier than the formula says.
  - What that means: halve the pressure, halve the strength. Halve the radius, an eighth of the strength. So ears,
    arms and the tail tip flop first, legs later, the torso last. And a limb folds at **one spot** (its narrowest or
    most loaded, usually the joint), not in a smooth curve.
- **Two phases of deflating** (my estimate, backed by the makers' instructions to pinch the valve and press on the
  toy):
  - Valve opened on a firm toy: a hiss at about a litre a second through a 6 mm valve. But the toy only has to lose a
    few percent of its air to go from firm to slack, so within seconds the hiss dies. He is now the same size, soft,
    and can no longer hold himself up.
  - After that the only push on the air is the weight of the skin itself (about 3 Pa against 2,000). Left alone, a
    100 litre toy would take most of an hour to go flat. Hug him, sit on him or roll him up and it takes seconds.
  - Many valves also have a flap, so nothing comes out until the valve is pinched.
- **Sealed air moves instead of squashing** (my estimate): going from slack to firm is a pressure change of 1 to 3
  percent of the atmosphere, so the air's volume changes by about that much. Squeezing a sealed, slack toy moves the
  air to wherever the skin is loose. When the skin is tight everywhere, he suddenly feels hard.
- **Air rises, load presses** (reasoning): in a slack toy the air ends up in whichever parts are highest and least
  leaned on. Parts under his own weight flatten first.
- **Uneven and stop-start** (already in the roadmap, and the kink formula agrees): folds pinch the passages, so a limb
  behind a kink keeps its air (a "pillow") until pressed, then gives it up with a pop. The same in reverse when
  inflating.

---

## 4. Water inside while he crumples

- **Water is heavy, and that changes everything.** One litre is one kilogram. The lab's toy is about 1.4 m tall and
  holds on the order of 100 litres (my estimate), so the default 45% fill would be around 50 kg. A real vinyl toy
  could not stand up with that in its legs. The game should treat the water's weight as a look, not as a real load: a
  "how heavy the water acts" setting, well below real.
- **Water holds the skin out without any air.** Every centimetre of depth adds about 100 Pa, so 20 to 30 cm of water
  presses on the skin below it as hard as the air in a firm toy (my estimate). Below the water line: round, tight,
  smooth, bulging most at the bottom, like a water balloon. Above it: only as firm as the air.
- **Three looks, depending on what is above the water:**
  - Plenty of air above: a free water surface that sloshes and makes waves. This is what the lab does today.
  - A little air: one bubble under the skin that always finds the highest point, like the bubble in a spirit level.
    Tilt him and it runs along under the skin.
  - No air: no water line at all. The skin lies on the water. Push it and the whole blob wobbles slowly and settles
    quickly, like a waterbed. On the ground it is a low, rounded cushion.
- **Water helps the air out.** A puddle wants to spread, spreading flattens the bag, and that pushes the air above it
  towards the valve. A toy with water in it and the valve open ends up shrink-wrapped round its water.
- **Squeezing a part with water in it:** the water can't squash, so it leaves through the joint at the speed the joint
  allows, and the far side bulges. If the joint is pinched shut the part just feels hard and bulges sideways.
- **Picked up by one limb:** the water runs to the lowest hanging part, which swells into a teardrop. Everything above
  hangs flat like wet washing, its two sides stuck together.
- **Water through a flat limb:** it has to pry the two layers apart as it goes, so you see a bulge travelling down the
  limb (a snake swallowing an egg), slower than through an open tube. This is the visible "stream through a joint"
  the P1 notes wanted, and it only needs the limb's flatness to follow the water front.
- **Glugging:** when a firm, sealed part drains downwards through one opening, air has to come back up the same
  opening, so it glugs. A slack part doesn't glug: its skin just follows the water out.
- **It never fully empties:** drops and thin puddles stay in the creases, and wet layers cling.

---

## 5. How to build it for three.js on an iPhone (plan, not built)

### 5a. Which approach

| Approach | What it is | iPhone | Verdict |
|---|---|---|---|
| A. Amounts + shaped collapse | Per part: water, air, a flatness number; wrinkles as shading | About the cost of today's lab | **Recommended** |
| B. Coarse cloth cage | A few hundred points with a "keep this volume" rule (the standard game trick for balloons) | The maths is cheap; drawing water inside a free-form skin and stopping the skin passing through itself are not | Only if A looks wrong |
| C. Real cloth + fluid | Blender's cloth "Pressure" and fluid | Not real time | For rendered frames only (already the roadmap's plan) |

Why A: the water lab is limited by how many pixels it shades (it throws pixels away and sets depth per pixel), not by
its maths. A adds a few numbers per part and one texture look-up in the skin's shader. It needs no extra drawing
passes, no extra render targets and no WebGPU.

### 5b. The model

Per container (body, head, each arm, each leg, tail: the same seven as now):
- **Water**: an amount in real units, never worked out from a percentage of the container (see fix 1 in section 6).
- **Air**: an amount too. Sealed: it stays. Valve open: it leaves at a rate that goes with the square root of the
  pressure, which is near zero when slack unless something presses.
- **Room**: how much the skin can hold when round. Slack = 1 - (water + air) / room.
- **Pressure**: zero while there is slack; climbs steeply once water + air fill the room. Add the water's depth for the
  skin below the water line.

Rules, in the order they would be built:
1. **Flatness per part.** Each tube and ball gets a seam direction (like the weld line on a real toy) and flattens
   across it, getting wider so its skin length stays the same (up to 1.57x at fully flat). The container's flatness is
   solved so its room equals water + air. Parts below the water line are held round by the water; the air-only parts
   share what is left; parts lower down or leaned on go flat first.
2. **The water maths carries over.** Squashing a part is a plain scaling, and under a scaling a flat surface stays
   flat and volumes just multiply by a known factor. So the lab's level-finding (ball caps), the per-pixel cut and the
   "is this point inside" test all still work if they are done in the part's un-squashed space. No new water code.
3. **Limp joints.** Each joint gets a strength from the fold formula (pressure x radius cubed). Below what the pose
   asks of it, the limb stops following the animation and hangs or lies as a short chain of points (the spring-bone
   idea the roadmap already has for hair and tails). Fully slack, he is a heap on the ground.
4. **Pinched openings.** The lab's joint openings get narrower as the joint folds or flattens, down to shut. That
   alone gives trapped pillows, the pop, the stop-start filling, and the travelling bulge.
5. **Air has a say in the water flow.** Water can only enter a part that has slack or can give up air.
6. **Wrinkles as shading.** Two or three small repeating bump textures, made in the page at start-up (single file),
   blended in by slack: seam puckers (always a little), long buckles on the inside of a bend (fine when firm, coarse
   when slack), messy crumple (flat and bunched). On see-through vinyl, wrinkles show almost entirely through
   highlights and the more opaque edges, which is what the skin shader already draws. Where a part is flat, the front
   and back walls overlap and it looks darker by itself, as real tinted vinyl does.
7. **The no-air look.** When a container has water and no air, hide the water line and let the skin sit on the water;
   swap the slosh for a slow, quickly settling wobble.

### 5c. What to test in the lab first

A "Deflate" group in the Pooltoy Water Lab: an Air slider beside Water, a Valve open / shut switch, a "Press him"
drag, and moves to judge by eye: open the valve and watch him go soft then stay puffy; press to flatten; flatten with
water inside; pick him up by an arm; pump him back up from flat with one limb kinked.

**Decided: seams (user, 2026-11-12).** Front and back panels, like a cookie. The seam follows the sides of his body:
down the outside of each arm and leg, up the inside, under the armpits and through the crotch. No seam round the
waist like a belt (leaves the waist free if he wears clothes later).

What follows from that:
- Every part of the body, head, arms and legs flattens the same way: front to back, in his own body's directions (so
  it turns with him). One flatten direction for the whole cookie, which keeps the maths simple.
- Fully flat he is a cut-out of himself seen from the front, lying on his front or back, each part up to 1.57x wider
  than it was thick.
- Seam puckers run along his outline (sides, armpits, inside legs), never as a ring round the waist. When he bends at
  the waist the lines there are buckles, which come and go, not a seam.
- The widened parts overlap when flat: the legs are closer together than their flat width, and the arms lie against
  the body. Real toys do this too. To build: flat limbs splay outwards a little, and what still overlaps simply lies
  on top (it shows as a darker patch through tinted vinyl).
- Two parts stick out front or back and can't join the cookie: the tail and the muzzle. Decided (user, 2026-11-12):
  they are made of a left and a right panel (seam along the top and underneath), flatten side to side, and
  fold over to lie against the body when he is flat. Paws are short enough to just squash.
- Lifted by the head, a flat toy hangs as a flat sheet facing front; lifted by a hand it hangs edge-on from that seam.

**Decided: deflated, he looks like a pile of clothes (user, 2026-11-12).** When popped, or when all the air is gone,
with a little water still trapped inside.

This fits the material and the cookie seams; they are two ends of the same thing:
- The flat cut-out is what he is when *laid out* (pressed flat, rolled up, packed). Dropped where he stood, limp film
  doesn't lay itself out: it comes down on top of itself. Vinyl this thin bends under its own weight within a couple
  of centimetres (section 2), so it piles in soft loops and folds, like a dropped raincoat rather than crumpled paper.
- How he gets there:
  - Popped: the hole is big, so the pressure is gone at once. The thin parts go first (ears, arms, tail), then the
    legs fold and the body comes down over them, slowed a little by the air still puffing out through the hole. A
    second or two, with one last sigh as the pile settles.
  - Leaked or let down: the same heap, reached slowly, slumping in steps as each joint gives way (section 3).
- What the pile looks like: flat parts lying over one another at odd angles, none of them quite flat (each fold keeps a
  soft loop 2 to 3 cm high), a few stray pillows of trapped air, darker where layers overlap, crumple wrinkles at
  their strongest, and seams showing as the pile's hard edges.
- The little water left: it runs to the lowest folds and sits there as small, tight, rounded bulges (the only smooth
  spots in the pile). Nudge the pile and they wobble and shift to the next fold down. Layers with a film of water
  between them cling and look darker and clearer.

How to build it within approach A:
- Each limb, the tail and the body become short chains of points that fall to the ground and come to rest on whatever
  is already under them (a simple stacking height, no true cloth collisions). The body needs two or three segments of
  its own so it can fold at the waist and chest instead of landing as one plank.
- Flatness stops just short of flat in a pile, so folds keep their soft loops; crumple shading at full.
- Trapped water uses the lab's water as it is, in whichever parts are lowest, each held open only as far as its water.
- Honest limit: a body made of tubes and balls can only fold where it has joints. The pile will read as limbs and
  body flopped over each other, with the fine crumpling drawn as shading. If that isn't "pile of clothes" enough, the
  fallback is a small cloth cage (approach B) used *only* for the deflated state. That is its easiest case: almost no
  water surface to draw inside it, and a few hundred points are cheap on a phone.
- To add to the lab's test moves: Pop (pick the spot), and "Let all the air out" with 5% water left inside.

**Decided: refilling, and a button to lay him flat (user, 2026-11-12).**
- Once he is popped or deflated, the player can summon a **green garden hose** (water) or a **super powerful bicycle
  air pump** (air).
- A **button lays him out flat** first. Not pressing it leaves him crumpled, exactly as he fell. So he can be refilled
  either way: unfolding from the pile where he lies, or from flat.
- The button can be undone after an accidental press.

Notes on building that:
- Undo is possible on an iPhone; nothing about the phone stands in the way. Easiest as a two-way switch, "Crumpled /
  Laid flat", instead of a one-way button: the pile's exact shape is kept (or worked out again from the same numbers,
  as everything in Mixmo is), so switching back gives the very same pile, not a new random one. An in-page button, no
  browser dialog.
- The two ways of filling should look different (section 3):
  - From the pile: the parts nearest the valve open first; kinked joints hold the rest back, then let go one at a time
    with a pop; he shifts and rolls as limbs straighten under him.
  - From flat: he rises evenly, like an air bed, thin parts firming up last.
- Air and water do different jobs. Air lifts him: joints get their strength back with pressure, so he can stand again.
  Water only rounds him out where it lies and pins him down with its weight; hose alone leaves him a full, wobbly blob
  on the ground. He needs some air on top to get up.
- The pump being "super powerful" is a good excuse to fill him in seconds instead of minutes.

Open design questions for the user:
- After a pop, does summoning the hose or pump also patch the hole (a visible patch sticker?), or does he leak from it
  until it is patched?
- How heavy should the water act (section 4)?
- Should a slack toy be able to walk at all, or does he need a minimum of air?

### 5d. iPhone notes

- Not measured here: the test browser draws in software and says nothing about a phone. The frame rate on the user's
  iPhone is still the open check from P1.
- No WebGPU on the user's phone, so no compute shaders; none are needed. Safari only gained WebGPU with iOS 26.
- Keep avoiding: extra render targets, refraction, float textures as render targets, self-colliding cloth.

---

## 6. Review of the "Improved" physics (`pooltoy-water-lab-with-textures.html`)

Checked by reading the code and by running every test move in a test browser at 30, 60 and 120 frames a second, plus a
violent shake.

**Holds up:**
- Waves: the wave speed matches the first slosh, the step size is safely inside the stable range, walls reflect, the
  grid averages zero. In the full test run the tallest wave is 5 to 6 (limit 9.5), and it settles to exactly 0.
- Frame rate barely matters: limb fill levels differ by under 1% between 30 and 120 frames a second.
- The damping uses the real scaling rule (smaller and shallower settles sooner).

**Two flaws, fixed in the attached file:**
1. **Water vanished for a few frames on every hard landing.** About 6% of all the water disappeared and came back
   (1 frame after a jump, 4 after a big drop). Cause: each tube is cut into balls by its *current* length, and the
   landing squash shortens the tubes, so a ball or two dropped out, the container counted as smaller, and the water
   amount (a percentage of the container) shrank with it. Fix: the ball count is taken once from the resting body.
   After: the total stays the same to 15 decimal places through every move.
   This is the same family of problem deflating will hit, which is why section 5b says water must be an amount.
2. **The wave pattern jumped when the surface tilted past about 64 degrees.** The wave grid's directions were rebuilt
   from the world each frame and swapped over at that tilt (29 swaps in 6 seconds of hard shaking; never in the test
   run, which peaks near 50 degrees). Fix: the grid's directions are carried along with the surface. After: 0 swaps.

**Not changed, worth knowing:**
- "Damping like real water" is the real *rule* but not the real *amount*: real water in a smooth tank this size would
  slosh for minutes (about a hundred times less damping, my estimate from the same NASA formula). The lab's value is a
  good look, and a soft skin and limbs would damp real water a lot too. It is a styling choice, not a measurement.
- Under violent shaking the flat surface swings past vertical (118 degrees) and the waves sit at their height limit
  for a second or so. Real water would be slamming the walls; a flat sheet can't show that. Could be capped if it
  bothers the eye.
- Water runs through joints about twice as fast as through a real hole of that size. Fine as a look.
- The skin is rigid and always fully inflated, the containers never change size, the openings never close, and air
  doesn't exist. Those are not bugs in P1; they are the list of what P2 adds.
- **Two versions of the lab have drifted apart.** `pooltoy-water-lab.html` (also in the export zip) has Game mode but
  not the Improved physics; `pooltoy-water-lab-with-textures.html` has the Improved physics but not Game mode. They
  need merging. Fix 1 applies to both (same code); only the textured file was changed here.

---

## Sources

Material and makers:
- Float thickness grades: https://development.everhem.com/great-pool-float-inflation-cheap-vinyl-conned-american-backyard
- Soft PVC stiffness (flotation garment patent): https://image-ppubs.uspto.gov/dirsearch-public/print/downloadPdf/4181993
- Pool liner vinyl standard (CFFA-P-101H): https://www.cffaperformanceproducts.org/content/pdfs/PoolLinerStandard.pdf
- Clear PVC film weights (Michelin Inflatable Solutions): https://inflatable.michelin.com/en/materials-and-covers/weldable-sealing-films
- "About 2 psi", low pressure / high volume (SportsStuff inflation guide): https://seasea.se/doc/SportsStuff%20Inflation%20Guidei.pdf
- Inflate until most wrinkles are gone; pinch the valve and press to deflate (Aqua Leisure): https://aqualeisure.com/?p=48
- Wrinkles remain when full (&Sunday): https://littlewhimsy.co.nz/pages/sunday-pool-float-info
- "Firm, but not hard" (Funsicle): https://funsicle.document360.io/docs/funsicle-water-games-lawn-play

Inflated tubes folding:
- Collapse of inflated beam robots under their own weight (McFarland and Coad, 2023): https://www.arxiv.org/pdf/2307.00089
- Wrinkling moment is half the collapse moment: https://www.fzt.haw-hamburg.de/pers/Scholz/ewade/2007/CEAS2007/papers2007/ceas-2007-160.pdf
- Reversible collapse, formula up to 45% off experiments: https://ctresources.info/ccp/paper.html?id=4931
- Mechanics and wrinkling patterns of pressurized bent tubes: https://arxiv.org/pdf/2402.17033

Wrinkles and thin sheets:
- Designing Inflatable Structures (Skouras et al., Disney Research, SIGGRAPH 2014): https://studios.disneyresearch.com/2014/07/27/designing-inflatable-structures/
- "Software Tackles Inflatable Structures" (CACM): https://cacm.acm.org/?p=225023
- Sheets that can't stretch wrinkle instead (flat-sealed inflatables, PNAS 2019): https://pmc.ncbi.nlm.nih.gov/articles/PMC6708383
- Exact solutions for the wrinkle patterns of confined elastic shells (Tobasco et al., Nature Physics 2022): https://arxiv.org/abs/2004.02839
- Geometry and physics of wrinkling (Cerda and Mahadevan, 2003): https://softmath.seas.harvard.edu/publication/geometry-and-physics-of-wrinkling/
- Wrinkle size with tension and curvature (Paulsen et al., PNAS 2016): https://pmc.ncbi.nlm.nih.gov/articles/PMC4747725

Game techniques:
- Position Based Dynamics tutorial slides (the "global volume: balloons" rule): https://matthias-research.github.io/pages/publications/PBDTutorial2017-slides-1.pdf
- Wrinkle Meshes (Mueller and Chentanez, 2010): https://matthias-research.github.io/pages/publications/wrinkleMeshes.pdf
- Swish, cloth in Madden NFL 21 (coarse shape plus bump textures): https://media.contentapi.ea.com/content/dam/ea/seed/presentations/seed-swish-cloth-simulation-madden-nfl.pdf
- WebGPU arrived in Safari with iOS 26: https://web.dev/blog/webgpu-supported-major-browsers
