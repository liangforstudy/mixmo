# Pooltoy deflating (P2): build plan, next steps (2026-11-12, updated 2026-11-13)

> **Status notes (added 2026-12-04, when the docs moved to GitHub):**
> - Section 7's "the Pooltoy Water Lab artifact has not been republished" is out of date: it was published as version
>   `1794531419-40b0` (see `pooltoy-lab-handover.md`).
> - The "x 5 passes" readout (section 8, P3-0) is now **6 passes**. Fixes made after P3-0 are in
>   `pooltoy-lab-handover.md` section 1; the rest of P3 is in `pooltoy-glb-plan.md`.
> - The lab merge into Mixmo is planned and partly built (M0 to M3) in `mixmo-pooltoy-merge-plan.md`.

Status: **P2-0 and P2-a built 2026-11-12, P2-b built 2026-11-13 (section 7); the rest is a plan.** New 2026-11-13:
WebGPU with a WebGL fallback and a switch (user's decision), planned as P2-w, then shelved by the user the same
night: the lab stays on WebGL. **P3-0, the GLB trial, built 2026-11-13** (section 8); the iPhone frame rate is the
part still to read. It turns `pooltoy-deflate-research.md` (section 5) into ordered steps, checked
against the code of `pooltoy-water-lab.html` as attached today (the merged file: Game mode, Improved physics, both
fixes) and against `roadmap.md`.

Steps are named **P2-a to P2-h**, like the game's G-a to G-d. Each has: what gets built, how to tell it is done, and
what it waits for. Sizes (small / medium / large) are my estimates of the work, not measurements.

Updated the same day with the user's decisions (section 4): several pooltoy characters with different body shapes;
water leaks out of holes like air; a pop is patched by the hose or pump, plus a reset; two valves.

Everything stays in the Pooltoy Water Lab until the deflating looks right. Moving it into Mixmo is the rest of P1 and
is not part of this plan.

---

## 1. The order at a glance

| Step | What | Size | Waits for |
|---|---|---|---|
| P2-0 | Checks before building: iPhone frame rate, a kept test script | small | **done** (fps number still welcome) |
| P2-a | Water and air become amounts (no visible change) | medium | **done** |
| P2-b | One part flattens: the Capsule body with a Flat slider | medium | **done** (iPhone fps to read) |
| P2-c | Air slider, valve, "Press him": the whole toy goes soft and flat | large | P2-b, iPhone check |
| P2-d | Openings pinch; air has a say in the water flow | medium | P2-c |
| P2-e | Limp joints: limbs flop, he can no longer stand | large | P2-c; answers 1 and 2 |
| P2-f | The pile of clothes, Pop, and Crumpled / Laid flat | large | P2-e |
| P2-g | Refilling: the green garden hose and the bicycle pump | medium | P2-d, P2-f |
| P2-h | Wrinkles as shading, and the no-air (waterbed) look | medium | P2-c (best after P2-f) |
| P2-i | Landing splash and free fall: light, cartoony water, with an old / new switch | medium | P2-a only |
| P2-j | Ground surfaces (grass first): what he lands on changes the landing | medium | P2-i; later |
| P2-k | Overpressure: filling a sealed toy squeezes its air; skin and seams decide what holds | medium | P2-c; bursting needs P2-f |
| P2-w | WebGPU drawer for PC / Mac, WebGL as the fallback and on a switch | medium to large | **shelved** (user, 2026-11-13) |

P2-i is about the water only, not the deflating, so it can be built any time after P2-a, even before P2-b.

P2-d and P2-e don't depend on each other and can be done in either order. P2-h's shading can be started any time
after P2-c if the flat parts look too clean to judge.

Two review points where you decide whether to go on:
- **After P2-b:** is the frame rate on your iPhone still fine with flattening in the shader? If not, the fix comes
  before anything else is added. (P2-b is built; this is the next thing to read on the phone: Capsule, Flat at 0,
  0.5 and as flat as it goes, Test run each.)
- **After P2-f:** how the heap reads. Decided (user, 2026-11-12): the look is "a deflating balloon animal, only
  huge", which is what approach A gives. So the cloth cage (approach B) is not planned; it stays a note in the
  research in case that changes.
- **After P2-b (new):** a short trial of a textured GLB model as a pooltoy (section 8, P3-0), before the tube-only
  drawing work of P2-c onwards.

---

## 2. What I found in the lab's code that the plan has to deal with

Four things. The first three change the steps below; the fourth corrects a line in the research.

1. **The lab's "amount" isn't litres, and a litre isn't the same size in every part.** The lab measures a part by
   adding up the balls it is cut into, and the balls overlap, so everything is counted roughly three times. Measured
   today from the lab's own body (resting pose):

   | Part | Lab's count | Real inside | Counted |
   |---|---|---|---|
   | Body | 204 L | 70 L | 2.9x |
   | Neck and head | 60 L | 16 L | 3.7x |
   | Each arm | 12.5 L | 5 L | 2.4x |
   | Each leg | 43 L | 15 L | 2.8x |
   | Tail | 32 L | 10 L | 3.1x |
   | Whole toy | 406 L | 112 L | |

   The whole toy really holds about 112 litres (the research guessed "on the order of 100", so that holds). The lab's
   total stays constant in its own count, which is why the conservation test passes. But water that runs from the
   head (3.7x) into an arm (2.4x) changes its real size by about a third on the way. Nobody sees that today. With
   air added it matters, because "water + air = room" is the rule everything hangs on. P2-a fixes it with one factor
   per part, measured from the body itself whenever a body is loaded.
   As built in P2-a, each spot inside him is given to exactly one part (the joints go to the body), which gives:
   body 59.2 L, head 13.0, each arm 4.7, each leg 11.0, tail 8.9; 112.4 L in all.
   The table is only the lab's current toy. There will be several pooltoy characters with different body shapes
   (user, 2026-11-12), so no number in it may be built in: every body gets its own room and factors, measured the
   same way.
2. **The Water slider is still a percentage, and it tops the water up every frame.** `levels()` compares the slider
   (a share of the total room) with what is there and adds or removes the difference through the body. As soon as
   flattening changes the room, that would create or delete water. Also one line caps a part's water at its room
   (`C.V=Math.min(C.V,C.full)`), which deletes whatever doesn't fit. Both go in P2-a.
3. **The surface test is already done in the world, so flattening needs less new shader code than the research
   assumed.** The cut ("is this pixel under the water?") and the search for where the line of sight meets the
   surface both use world positions. If the vertex shader squashes the tube, those keep working untouched. Only the
   last check, "is that spot inside this tube or ball?", has to be done in the part's un-squashed space. On the
   maths side, each ball needs just two extra numbers: how tall it now is in the surface's direction, and how much
   its volume shrank. There is room for it: tubes use 9 of the 16 per-vertex inputs an iPhone allows, and the toy
   uses 20 of 64 tubes and 38 of 96 balls.
4. **A flat part will not look darker by itself in the lab.** The research (5b, rule 6) says the front and back walls
   overlap when flat and so it darkens "by itself, as real tinted vinyl does". As I read the skin passes, every part
   already shows exactly two layers (far wall, then the nearest front wall) whether round or flat, and a stencil
   mark stops overlapping parts from tinting a pixel twice. So where a flat arm lies on the flat body, nothing gets
   darker. The darker patches in the pile have to be built: P2-h lets the far-wall pass tint up to two or three
   times where parts overlap.

Also noted: the research file's section 6 still says the two lab files need merging. The roadmap says that was done
today, and the attached lab confirms it (it has Game mode, Improved, the ball count taken from the resting body, and
the carried wave axes). That line in the research is out of date.

---

## 3. The steps

### P2-0: checks before building (small)

- **iPhone frame rate on the merged lab.** Still the open check from P1. Open the lab on the iPhone, press Test run,
  read the "fps" in the top-left readout while he runs and during the flip. This number is the budget for all of
  P2. The published artifact is still the pre-merge file, so it needs republishing first (or use w3schools).
  - **No Mac needed** (user asked, 2026-11-12: no MacBook to hand for profiling). The readout's fps number and
    "this felt laggy here" are enough to go on. A Safari recording from the Mac is only for later, if it is slow and
    the cause isn't obvious. Not a blocker for any step.
  - If it sits near 60: go on.
  - If it sits near 30 or dips: before P2-b, try the cheap savings (draw at 1.5x sharpness instead of 2x, fewer
    sides on the tubes) and measure again.
- **A kept test script for the lab** (`lab.py`, added to `mixmo-tests.zip`). The roadmap notes the lab has none; the
  earlier checks lived in a scratch folder and are gone. It drives the lab through `LAB.step`: every test move in
  both water versions and both container modes; no bad numbers; settles to 0; total water constant. P2-a needs it
  as its "nothing changed" proof. Each later step adds its own checks to it. Run only after large changes, as agreed.
- **Two answers** still open (section 4). Neither blocks P2-a to P2-d.
- **One session at a time on the lab file.** The two lab files drifted apart once already today.

### P2-a: water and air become amounts (medium; no visible change)

What changes:
- Each container stores its **water** in real litres, using the per-part factor from finding 1. The factor is
  measured by sampling the resting body each time a body is chosen, so it works for any shape, not just this toy.
- **Ready for other characters.** The lab has "seven containers" written into it (body, head, two arms, two legs,
  tail). That becomes a list read from the body's own description: its parts, which container each belongs to, its
  openings, and its valves with where they sit. A new pooltoy character is then a new description, not new water
  code. The Capsule (one container, no limbs) is the first proof that nothing assumes seven.
- A running total of **water that has left him** (zero for now), so the test can check: inside + spilled = constant.
- The Water slider stops being a target that is enforced every frame. It becomes "pour in / let out through the
  belly valve": moving it adds or removes that much, once. Readout shows litres as well as percent.
- The cap that deletes water goes. Water that doesn't fit a part stays in the part it came from.
- Each container gets **air** (litres) and **room** (what the skin holds when round). To begin with, air = room
  minus water, sealed, so he is exactly as firm as today.
- Readout gains, per part: water, air, slack (1 - (water + air) / room).

Done when:
- `lab.py`: every test move gives the same picture and the same levels as before the change (to rounding).
- Total water and total air are constant through the full Test run and a hard shake.
- Water moving head to arm keeps its real litres.

### P2-b: one part flattens (medium; the technical risk, so it goes early)

Built on the **Capsule** body the lab already has (Look > Body > Capsule): one container, no joints.

What gets built:
- A "Deflate" group in the panel with one slider for now: **Flat** (0 round, 1 flat).
- The tube and ball are squashed front to back (in his own body's directions, so it turns with him) and widened
  sideways so the skin length round the part stays the same: up to 1.57x at fully flat. The widening for each flat
  value comes from a small table made at start-up.
- Shader: squash in the vertex shader; the "inside this part?" check in un-squashed space (finding 3).
- Maths: level-finding with the two extra numbers per ball; the wave grid's "which cells are inside the body" test
  gets the same treatment.
- Water holds the part open: Flat can't go past the point where the room equals the water. The slider shows where
  it stopped.

Done when:
- Flat = 0 is the same picture as today.
- Dragging Flat with water inside: the level rises as he flattens, the amount stays constant, the surface still
  sloshes and still cuts cleanly at the walls.
- Test run at Flat 0.5: settles flat, no bad numbers.
- **Review point:** frame rate on the iPhone at Flat 0, 0.5 and 1.

### P2-c: air, valve and "Press him" on the whole toy (large)

What gets built:
- **Air** slider beside Water (pumps in / lets out, like the water slider).
- **Two valves, each with its own Open / Shut switch** (user, 2026-11-12), so either or both can be open: the
  **belly button** (in the body) and the **mouth** (in the head: inside the jaw on characters that have a hinged
  jaw, at the mouth on those that don't, like the lab's toy). A valve is a hole at a real spot on the skin.
- **Water leaks out of an open valve too, like air** (user, 2026-11-12). The rule: what leaves through a hole is
  whatever is at the hole. Above the water line, air; below it, water, pushed by its own depth and by any pressing.
  What follows, and worth seeing on purpose:
  - Standing, belly valve open: the water above his belly button pours out; what is below it stays.
  - Standing, mouth valve open: only air leaves, until he is tipped or squeezed.
  - Upside down it is the other way round.
  - Water that has left is gone from him and added to the "spilled" total.
  - **Spilled water is seen** (user, 2026-11-12): a simple stream from the hole and a puddle under him that grows
    with the spilled total. Drawn only; it never flows back in. How the puddle behaves on grass or on hard ground
    is P2-j.
- Flatness is no longer a slider: it is **solved per part** so that room = water + air. The order from the research:
  parts below the water line are held round by the water; air-only parts share what is left; parts lower down or
  leaned on go flat first.
- Flatten directions as decided: body, head, arms, legs front to back (the cookie); **tail and muzzle side to side**.
- **Pressure** per container: zero while there is slack, climbing steeply once water + air fill the room; plus the
  water's depth below the water line. Shown in the readout.
- **The two phases.** Valve open on a firm toy: he loses a few percent of air within seconds and goes slack at the
  same size. After that almost nothing leaves unless he is pressed.
- **Press him:** a third setting on the Drag button (camera / shake him / press him). Pressing a part squeezes its
  air (and water) out to wherever the skin is loose; with the valve open, out of the toy.
- Air moves between parts through the same openings as water. It has no weight, so it evens out fast and ends up in
  the highest, least leaned-on parts.

Done when (the research's moves to judge by eye):
- Open the valve: he goes soft in seconds, then stays puffy.
- Press him: he flattens under the finger; let go with the valve shut and the air comes back.
- Squeeze one part sealed: another bulges, then he suddenly feels hard.
- Mouth valve open with water inside, pressed: he ends up shrink-wrapped round his water.
- Belly valve open, standing: he drains down to his belly button and no further.
- `lab.py`: air and water only ever leave through an open valve; water inside + spilled is constant; water + air
  never exceed the room.

He still stands like a statue at this stage, however slack. That is P2-e.

### P2-d: openings pinch, and air has a say (medium)

What gets built:
- Each joint opening gets an "open" amount from the flatness of the parts on both sides (and, after P2-e, from how
  far the joint is folded), down to shut. `flows()` uses it.
- Water can only enter a part that has slack or can give up air; the air goes the other way through the same joint.
- Flatness **per tube** inside a limb, not one value per limb, so a flat arm opens where the water has got to. That
  is the travelling bulge (the snake swallowing an egg) and the visible "stream through a joint" P1 wanted.
- A "Kink" test button per limb, to pinch a joint by hand until P2-e folds them for real.

Done when:
- Flatten him with one limb kinked: that limb stays a puffy pillow; press it and it pops open and empties.
- Tip water into a flat arm: a bulge travels down it, slower than through a round arm.
- A firm sealed part can't take water it has no room for.

Not in this step: the glug (air coming back up through one opening). Small; add it if the drain looks too smooth.

### P2-e: limp joints (large; needs answers 1 and 2)

What gets built:
- Each joint gets a **strength** = pressure x radius cubed (the fold formula), and a **load**: the weight it has to
  carry in the pose, with the water's weight scaled by the "how heavy the water acts" setting (answer 1).
- Below its load a joint folds **at one spot** like a hinge, and unfolds when the load goes. Order falls out of the
  formula: ears, arms and tail tip first, legs later, torso last.
- A folded limb stops following the animation and hangs or lies as a short chain of points (the spring-bone idea
  already on the roadmap for hair and tails). Tube lengths are kept.
- The torso is one tube today. It becomes two or three, so the body can fold at the waist and chest.
- **Slack walking: both ways, on a switch** (user, 2026-11-12; to be judged once it can be seen).
  "Slack toy can walk: Off" = below a minimum of air he slows, sags and sits down, and can't walk while a leg joint
  is folded. "On" = he walks whatever his air, legs flopping; in the game this is in effect a god mode. A slider
  sets the minimum of air.
- A "Pick him up" drag (by the head, by a hand): the water runs to the lowest hanging part, which swells into a
  teardrop; everything above hangs flat.

Done when:
- Let the air out slowly while pressing: ears flop, then arms, then the tail; the legs fold at the knees; the body
  comes down. Pump him back and each joint straightens.
- Lifted by the head he hangs as a flat sheet facing front; by a hand, edge-on.
- `lab.py`: no tube changes length; nothing goes under the ground.

### P2-f: the pile, Pop, and Crumpled / Laid flat (large)

What gets built:
- The chains fall and come to rest on whatever is already under them (a simple stacking height, no cloth
  collisions). In a pile, flatness stops just short of flat so folds keep their soft loops.
- **Pop** (tap the spot): pressure gone at once; thin parts first, legs fold, the body comes down over them, slowed
  a little by the air still leaving; one last sigh.
- **The pop hole leaks water as well as air**, by the same rule as a valve (P2-c): a hole below the water line lets
  the water above it out; a hole high up lets out only air until the pile settles over it. So where he is popped
  decides how much water is left trapped: popped at a foot he ends nearly dry, popped at an ear he keeps most of it.
- **Let all the air out** with 5% water left: the same heap, reached slowly, in steps.
- The trapped water sits in the lowest folds as small tight bulges, using the lab's water as it is; nudge the pile
  and it moves to the next fold down.
- **Crumpled / Laid flat** as a two-way switch (in-page, no browser dialog). The pile's pose is kept, so switching
  back gives the very same pile.

Done when:
- Pop from standing, from a run, and in mid-air all end in a settled heap with nothing through the floor.
- Laid flat is the cut-out of himself, parts up to 1.57x wider, limbs splayed a little; Crumpled brings back the
  same pile exactly (`lab.py` compares the poses).
- **Review point:** does it read as a pile of clothes? If it reads as "a doll that fell over", the next step is a
  short trial of the cloth cage for the deflated state only, before P2-g.

### P2-g: refilling with the hose and the pump (medium)

What gets built:
- Two summon buttons, shown once he is popped or deflated: **green garden hose** (water) and **super powerful
  bicycle pump** (air). Each goes on the belly button or the mouth, whichever valve is chosen; the other valve
  should be shut or it leaks what is being put in.
- **Summoning either one patches the pop hole** (user, 2026-11-12), shown as a patch sticker on the spot.
- **Reset**: one button that makes him as good as new (user, 2026-11-12): no hole, no patch, standing, firm, the
  starting water, nothing spilled. In-page "Sure?", no browser dialog. Separate from "Start fresh", which clears
  the lab's saved settings.
- From the pile: parts nearest the valve open first; kinked joints hold the rest back, then let go one at a time
  with a pop; he shifts and rolls as limbs straighten under him.
- From laid flat: he rises evenly like an air bed, thin parts firming up last.
- Air gives the joints their strength back, so he stands up. Hose alone leaves a full, wobbly blob on the ground.
- Which valve is used changes the fill: from the mouth the head opens first, from the belly the body does.

Done when:
- After a pop, summoning the hose or pump shows the patch and nothing leaks from that spot any more.
- Reset from any state (popped, piled, laid flat, half full) gives the same fresh toy every time.
- Pump from the pile and from flat look clearly different, and both end with him standing and firm.
- Hose only: he never stands. Hose, then pump: he gets up, sloshing.
- Fill, pop, fill again, three times in a row: amounts still add up, no stuck kinks.

### P2-h: wrinkles as shading, and the no-air look (medium)

What gets built:
- Three small repeating bump textures made in the page at start-up (single file, no downloads): seam puckers, long
  buckles, messy crumple. Blended in by slack; they only change how the skin catches the light.
  - Seam puckers: always a little, along his outline (sides, armpits, inside legs), never as a ring round the waist.
  - Buckles: on the inside of a bend, fine when firm, coarse when slack; tidy lines along limbs and at joints.
  - Crumple: on the head and belly, and at full strength in the pile.
- **Darker where layers overlap** (finding 4): the far-wall pass may tint a pixel up to two or three times where
  parts lie on each other.
- **The no-air look:** when a container has water and no air, the water line is hidden and the skin sits on the
  water; the slosh is swapped for a slow, quickly settling waterbed wobble. With a little air: one bubble under the
  skin that runs to the highest point.

Done when:
- Half-inflated looks the most wrinkled; firm shows only seam puckers; laid flat is nearly smooth.
- The pile shows darker patches where parts overlap.
- A part with water and no air has no water line and wobbles when pressed.
- Frame rate on the iPhone unchanged from P2-f (one extra texture look-up, no extra passes).

### P2-i: landing splash and free fall (medium; needs only P2-a)

The user's brief (2026-11-12): the water is light and cartoony. Landing from a jump or a fall sends it splashing
vigorously inside him, like a pebble thrown into the middle of a pond, and how strong is adjustable. Simply jumping
puts the water into zero-gravity free fall. A switch between old and new, to compare.

What the lab does today (this stays as "As before"):
- In the air the water is already weightless, but all that shows is the surface holding still where it was.
- On landing the surface dips into a bowl and, with Improved, rings run **in from the walls** and meet in the middle.
  Waves are capped at a height of 10 and only the body has them; limbs have a flat surface.

What gets built (the "Splash" side of the switch):
- **Landing: As before / Splash**, and a **Splash strength** slider.
- **The pebble.** On landing, a sharp push at the middle of the body's surface, sized by how fast he came down, so
  a column jumps up and rings run **outwards**, hit the walls and come back. A big drop is much bigger than a hop.
- A higher wave limit for the splash, so it can reach well up the walls.
- Limbs get a kick too (their surface jolts and rocks), since they have no wave grid.
- **Free fall you can see.** In the air the water lets go: the surface loosens, domes up and drifts slowly with
  whatever motion it had at take-off, instead of freezing. Then it slams down on landing.
- Optional, if the surface alone doesn't read as "vigorous": a few drops thrown up inside him that fall back in.
  Drawn only; they don't count as water.

Honest limit: the surface is one sheet with a height at each spot, so it cannot fold over or break into spray by
itself. The pebble column and rings are what it can do; the drops are the fake for the rest.

Done when:
- Hop, Jump and big Drop give clearly different splashes; switching to "As before" gives exactly today's picture.
- It always settles flat again, and the amount of water is constant throughout.
- Frame rate on the iPhone unchanged (no extra drawing passes; the drops are a handful of points).

### P2-j: ground surfaces (medium; later, user's naming)

He is usually on grass when he lands; ground surfaces come later and get their own step (user, 2026-11-12).

What it would cover (to be designed when it starts):
- A **Ground** choice in the lab, grass first, then harder ones (paving, pool tiles).
- What the ground changes: how hard the landing is (grass gives a little, so a softer, longer splash; hard ground
  a sharp one), how much he squashes and bounces, and how the deflated pile settles.
- Where spilled water goes: soaks into grass, puddles on hard ground (the puddle itself comes with P2-c).
- Pops: what is sharp enough to pop him is a ground question too.
- Links to the game's shelved terrain work (G-d), which decides what the ground is under him at any spot.

### P2-k: overpressure, skin and seams (medium; user's idea, 2026-11-12)

The idea: he is 100% air and sealed, and water is poured in. The air has nowhere to go, so it is squeezed and its
pressure rises. How much he can take depends on his skin and his seams.

What happens today: since P2-a, pouring water in simply pushes the same amount of air out. That was a stand-in
until valves exist.

How it works once valves exist (P2-c): the hose seals the valve it is on. If the other valve is shut, the air
stays, and the pressure follows the squeezing rule (pressure x space stays the same). In real numbers (my
estimates from that rule; the two reference points are from the research's sources):

| Water poured into a sealed, full toy | Extra pressure | Feels like |
|---|---|---|
| 2% of his room (about 2 L) | 2 kPa | a firm pooltoy (1 to 3 kPa) |
| 5% (about 6 L) | 5 kPa | drum-tight |
| 12% (about 13 L) | 14 kPa | a towable tube, "about 2 psi" |
| 50% | 100 kPa | far beyond any toy |

So a real vinyl toy has very little headroom: a few litres too many and something gives. Where real seams let go
was not looked up; treat the table as the shape of the rule, not as a spec. The same rule covers pumping too much
air in, and sitting on a sealed, firm toy.

What gets built:
- **Pressure from the amounts** (replaces "climbs steeply" in P2-c with the squeezing rule), shown in the readout.
- **Taut skin.** As pressure rises the skin stretches a little (a few percent more room), wrinkles vanish, he gets
  rounder and harder, and the slosh gets snappier. A **Stretch allowed** setting: real vinyl (a few percent) up to
  cartoon (he visibly balloons).
- **Seam strength**, per character: the pressure his seams hold. Each seam's load is pressure x the part's radius,
  so the fattest part (the belly) is strained most, and with water inside, the lowest seams carry the water's
  depth on top. A strain bar per part in the readout.
- **What gives**, in order: first the valve plug (the open valve's cap pops out, or the hose is pushed off: a
  harmless release), then a seam starts to hiss (a slow leak at the most strained seam, air or water by the
  leaking rule), then he pops (P2-f).
- A switch "Overpressure: Off / On", so the lab's other moves can be tested without popping him.

Done when:
- Sealed and full, hose on: the pressure number climbs as in the table; he goes taut, then the chosen failure
  happens at the chosen strength.
- With the other valve open, the same filling just pushes air out and nothing strains.
- Pumping air into a full toy and pressing a sealed firm toy strain him the same way.

Decided (user, 2026-11-12): all three failures, in that order (plug, then hiss, then pop). Still to decide when it
is built: how cartoony the stretch is.
The pressure number and the taut look can come with P2-c; the hiss and the pop need P2-f.

### P2-w: WebGPU, with WebGL as the fallback and on a switch (medium to large; user, 2026-11-13)

**Shelved (user, 2026-11-13), after reading the two ways below.** The lab stays on WebGL for now; this section is
kept for when it comes back. Nothing in P2-c onwards waits for it.

Decided (user, 2026-11-13): it draws with **WebGPU** where the browser has it, and falls back to **WebGL** where it
doesn't. WebGPU is the PC / Mac testing side. A **switch** lets a PC (or Mac) draw with WebGL anyway, to see what the
phone gets. This replaces the research's line "WebGL only" (5b), which was written for the iPhone alone.

What I checked (2026-11-13):
- three.js's WebGPU renderer (`WebGPURenderer`, from `three/webgpu`) can't run the lab's shaders. Its manual says
  custom `ShaderMaterial` / `RawShaderMaterial` and `onBeforeCompile` patches are not supported there and have to be
  rewritten in TSL, three.js's shader language written in JavaScript, which it turns into WGSL for WebGPU or GLSL
  for WebGL 2. It has its own WebGL 2 fallback, and a `forceWebGL` option, which would be the switch.
- Everything the lab draws is custom: the five passes (far wall, water front and back, near wall twice), tubes and
  balls placed by the graphics chip, the per-pixel cut, the written depth, the stencil mark, and since P2-b the
  squash. So WebGPU means porting `TUBE_VS` / `BALL_VS` (with `SQZ_GLSL`), `WATER_FRONT`, `WATER_BACK` with
  `IN_TUBE` / `IN_BALL` (with `UNSQ_GLSL`) and `SKIN_FS`. Mixmo needs the same when it gets WebGPU: its tubes are
  patched into three.js's stock materials with `onBeforeCompile` (`tubeMat`).
- **iPhones can have WebGPU too:** Safari 26 (iOS 26, iPadOS 26, macOS Tahoe 26) has it on by default. So "WebGPU on
  PC / Mac" isn't automatic: a phone on iOS 26 would pick WebGPU as well, unless phones are told to use WebGL. The
  user's iPhone was on iOS 18.5 in the notes of 2026-11-09 (no WebGPU).

Two ways to build it:
- **A. One drawer, in TSL.** `WebGPURenderer` everywhere: WebGPU where there is one, its WebGL 2 backend
  elsewhere; the switch is `forceWebGL`. One copy of every shader. The risk is the phone: it would no longer use
  today's `WebGLRenderer`, which runs the lab at 58 to 60 fps. One report on the three.js forum (r181, thousands of
  small meshes) measured the forced WebGL 2 backend several times slower than `WebGLRenderer`. Whether that holds for
  this lab (two instanced draws per pass) is unknown until measured.
- **B. Two drawers.** Today's `WebGLRenderer` with its GLSL stays as the WebGL drawer, so the phone keeps exactly
  what it has; a second drawer, `WebGPURenderer` with TSL, is used where WebGPU exists. The switch picks the WebGL
  drawer. Two copies of every shader, kept in step: every later step that touches drawing (P2-c's stream and
  puddle, P2-h's wrinkles, P3's mesh water) changes both, and the two pictures are compared.

My suggestion: a short trial first (**P2-w0**): port the five passes to TSL, put the trial build on the iPhone with
`forceWebGL`, and compare its fps with today's lab. Same fps: A (one copy of the shaders). Clearly slower: B.

What gets built either way:
- **Graphics: WebGPU / WebGL** in Look, remembered; WebGPU is offered only where the browser has it. The readout's
  first line says which is drawing ("60 fps, WebGPU").
- Loading: the WebGPU build of three.js from jsDelivr, same version as now; `renderer.init()` is waited for. If
  WebGPU fails to start, it falls back to WebGL and says so in the view; if three.js can't be downloaded at all, the
  message stays as it is today and the controls keep working.
- `lab.py` is not affected (it never draws). The picture checks (as for P2-b: paused, drawn once, compared) are run
  for both drawers.

Done when:
- PC Chrome and Mac Safari draw with WebGPU, and the readout says so; the picture matches WebGL by eye (small
  differences from the different chip paths are expected).
- The switch set to WebGL on a PC gives exactly the picture of the lab before P2-w (pixel compare).
- Without WebGPU (iOS 18): WebGL, no message.
- Frame rate on the iPhone unchanged.

Where it goes: it waits for nothing. Best before P2-c, because every later step adds shader code that would
otherwise have to be ported afterwards. Questions for the user: A or B (after the trial); and once the iPhone is on
iOS 26, should it draw with WebGPU or stay on WebGL by default?

---

## 4. Answers needed from you

Decided (user, 2026-11-12), now built into the steps above:
- **Different pooltoy characters with different body shapes.** Nothing is tied to one shape (finding 1, P2-a).
- **Water can leak out of holes, like air**, when he is deflated at will (an open valve) or popped (P2-c, P2-f).
- **After a pop, the hose or pump patches the hole**, and there is a **Reset** that makes him as good as new (P2-g).
- **Two valves**, the belly button and the mouth (inside the jaw on characters with a hinged jaw), each opened or
  shut separately, so both or either (P2-c).

- **How heavy the water acts: light and cartoony, adjustable.** Light enough that a landing sends it splashing
  vigorously (P2-i). For the joints in P2-e that means a low weight setting; I'll start it at about a tenth of real
  and leave the slider.
- **Ground surfaces get their own later step, P2-j.** Grass is the usual ground.

- **Spilled water can be seen** (P2-c: a stream and a puddle).
- **A slack toy can and cannot walk: adjustable**, decided once it can be seen; "can walk" is roughly god mode in
  the game (P2-e).
- **iPhone, by eye:** shaking him and flipping him upside down look stable and playable (user, 2026-11-12, before
  P2-a).
- **iPhone, frame rate** (user, 2026-11-12, lab with P2-a): the Test run shows 58, usually 59 to 60. Pressing a
  move button dips it to 55 for about a second. The lab's own work at a button press is too small to measure and
  its maths is about 0.2 ms a picture whatever the move (test browser), so the dip is most likely Safari handling
  the tap. Not confirmed on the phone. This is the budget P2-b is measured against.
- **Overpressure** is on the plan as P2-k; all three failures, in order.
- **The deflated look is a huge deflating balloon animal** (smooth squashed parts, limbs flopping, wrinkles painted
  on). Faking is fine as long as it looks convincingly cartoon or real; the user will steer on results.
- **Textured pooltoys from GLB imports** are wanted (user asked, 2026-11-12). Planned as P3, section 8.
- **WebGPU, with WebGL as the fallback** (user, 2026-11-13): WebGPU is the PC / Mac testing side, and a switch runs
  WebGL on a PC. Planned as P2-w.

- **P2-w shelved** (user, 2026-11-13): the lab stays on WebGL. Its two open questions (one drawer or two; WebGPU on
  an iOS 26 iPhone) wait until it comes back.
- **Next is P2-c** (user, 2026-11-13).

Open (2026-11-13):
- P2-b's review point: the frame rate on the iPhone with the Capsule at Flat 0, 0.5 and as flat as it goes.

---

## 5. Left for after this plan

- The deflating inside Mixmo, with the rest of P1 (water as a "3D look" option on Mixmo's characters).
- The ring pooltoy (a hole through the body) and separate chambers with their own pressure.
- Packing into a box or zip bag (fold poses).
- Blender: cloth "Pressure" and fluid for rendered frames.

---

## 6. Lines to carry into roadmap.md

- Plan at a glance, "Later": **P2** now has a build plan, `pooltoy-deflate-plan.md`: steps P2-0 to P2-h; first up
  are the iPhone frame-rate check and a kept test script for the lab (`lab.py`).
- Pooltoys track, P2: P2-0 and P2-a built 2026-11-12; the Standard fake water and "As before" physics removed from
  the lab; overpressure idea added as P2-k. (Done in the `roadmap.md` handed back 2026-11-12.)
- Pooltoys track, P1 limits: the lab's amounts count overlapping balls (406 L counted, 112 L real; 2.4x to 3.7x by
  part). Fixed in P2-a.
- Handoff, Files: `pooltoy-deflate-plan.md`.
- Pooltoys track, P2, decided (user, 2026-11-12): several pooltoy characters with different body shapes; water leaks
  out of holes like air (open valve or pop); the hose or pump patches a pop, and a Reset makes him as good as new;
  two valves, belly button and mouth (inside the jaw where there is one), opened separately. This settles two of
  the research's open questions (the patch, the valve); "how heavy the water acts" and "can a slack toy walk" remain.
- `pooltoy-deflate-research.md`, section 6, last bullet: the two lab files were merged 2026-11-12; and 5b rule 6,
  "looks darker by itself", doesn't hold in the lab's drawing (see finding 4 here).
- (2026-11-13) Plan at a glance and the Pooltoys track: P2-b built; P2-w added (WebGPU, WebGL fallback, switch).
  Stage 4 and Part 3 "Decided": WebGPU where the browser has it, WebGL otherwise and on a switch. (Done in the
  `roadmap.md` handed back 2026-11-13.)
- `pooltoy-deflate-research.md`, 5b: "WebGL only: the user's iPhone has no WebGPU" is replaced by P2-w.

---

## 7. Built so far

### P2-0 and P2-a (2026-11-12)

Files: `pooltoy-water-lab.html` (changed), `lab.py` (new; goes into `mixmo-tests.zip`).

**P2-0, the kept test: `lab.py`.** `python3 lab.py pooltoy-water-lab.html`. It switches the page's own frame loop
off and drives the lab through `LAB.step`, so it needs no three.js and gives the same result every run (a few
seconds). Checks: every test move in four combinations (Researched with own limbs, Improved and As before; one
shared surface; Standard fake), no bad numbers, settles flat after the Test run and after a hard shake, water
constant; the Capsule; and the P2-a amounts. `--save` / `--against` compare the Test run's levels between two copies
of the lab; `--unit` counts every part 1:1 as the lab used to.

**P2-a, what changed in the lab:**
- **Real litres.** When a body is chosen, the resting body is laid on a grid of 1 cm cubes and every cube inside it
  is given to one part (`measure`). Each container gets its real room and a factor (`kf`) between the lab's own
  count and real size. Works for any body: the Capsule measures 181.8 L by the same code.
- **Water through a joint keeps its real amount** (`flows`). Before, head to arm changed it by about a third.
- **The Water slider pours once.** Moving it pours the difference in or out through the belly button (`pour`);
  between moves nothing is topped up. It is now a share of his real room (45% = 50.6 L).
- **No water is deleted.** Water that doesn't fit a part is poured on to the others; only if it fits nowhere does
  it count as spilled.
- **Air and room exist as amounts** (`AIR`, `ROOM`, `SPILL`). He is sealed and firm for now, so water + air = room
  and pouring water in pushes the same amount of air out.
- **Containers come from the body's description** (`DESC`): names, pour order, readout rows, and the two valves
  (belly button, mouth) as spots for P2-c. "Seven containers" is no longer written into the water code.
- Readout: two new lines, water "50.6 of 112.4 L" and air "61.8 L". `LAB.amounts()` gives every part's water, air
  and room for tests.

**Checked:**
- `lab.py`: 0 failures on the new lab (and on the lab as attached, for the checks that apply to it).
- Counted 1:1 (`--unit`), the whole Test run matches the lab as attached: biggest difference 2e-11 over 417 pictures
  x 7 parts. So nothing but the counting changed.
- With real litres the picture shifts slightly, as expected: standing, the body's water line sits 0.4 higher
  (56.5 against 56.1); through the Test run the body's level differs by at most 2.6 and its tilt by at most 0.6
  degrees; during the flips a part's fill differs by up to 23% for a moment (the head fills at a slightly different
  time); every part ends the run within 2% of before.
- Water and air constant to six decimals of a litre through the Test run and a hard shake; slider to 0.6, 0 and 1
  lands exactly; a flip after pouring changes nothing.
- The real page, drawing (test browser, toy and Capsule, a jump each): no errors.

**Found on the way, not changed:** when a limb is completely full, the "never past levelling out" limit in `flows`
is skipped (it needs a water surface in both parts), so only the frame's length limits the flow. At normal frame
rates that is harmless; with one giant 2-second step in a test it emptied both legs into the body at once. Worth a
proper limit when P2-d reworks the openings.

**Not done:** the "Pooltoy Water Lab" artifact has not been republished with this file.

### Standard fake and "As before" removed (2026-11-12, user asked)

- Gone from the lab: the "Water: Standard fake / Researched" buttons at the top, the "Physics: Improved / As before"
  switch, the "Standard fake: tuning" section, and their code (the wobble water, the fixed damping, their three
  settings and notes). The water is now always what was called Researched with Improved physics.
- Kept: "Each limb its own / One shared", and every tuning slider of the kept water.
- The tuning section is now "Water: tuning". The readout's first line is just the frame rate.
- An old saved choice of a removed mode is ignored (checked: the page loads and runs with one saved).
- Checked: the Test run is identical to the lab before the removal (difference 0 over 417 pictures x 7 parts);
  `lab.py` 0 failures. `lab.py` now tests own limbs and one shared surface, and still tests the removed modes on an
  older copy of the lab that has them.

**Next: P2-b**, one part flattens (the Capsule with a Flat slider). P2-i (the landing splash) could also go next:
it only needed P2-a.

### P2-b: one part flattens (2026-11-13)

Files: `pooltoy-water-lab.html` (changed), `lab.py` (new checks; goes into `mixmo-tests.zip`).

**What changed in the lab:**
- **Deflate** group under Water, with one slider, **Flat** (0 round, 1 flat), remembered with the other settings.
  It works on the Capsule (Look > Body > Capsule) with "Each limb its own"; on the toy, or with "One shared", it is
  greyed out and says why.
- **The squash.** The Capsule is pressed front to back in his own directions (`FLX`, `FLZ`, taken from his pose
  each frame, so it turns with him): thickness 1 - 0.96 x Flat (fully flat: 4%, about 2 cm at the belly), and
  widened so the skin round him keeps its length (Ramanujan's ellipse perimeter, solved once into a 101-step table,
  `FLW` / `flatWS`):

  | Flat | Width | Thickness | Room (share of round) |
  |---|---|---|---|
  | 0.25 | 1.21x | 0.76x | 92% |
  | 0.5 | 1.38x | 0.52x | 72% |
  | 0.72 | 1.49x | 0.30x | 46% |
  | 1 | 1.58x | 0.04x | 6.3% |

  Fully flat the exact widening is pi/2 = 1.571; the formula gives 1.577 (0.4% high).
- **Maths** (finding 3 held): each container carries its flatness (`fl`, `fw`, `fs`, `det`). Every ball is the same
  squashed shape, so the water below a surface is still a ball's cap, seen through the squash: exact, with two
  numbers per part, how far it reaches along the surface's direction (`sqz`) and how much its volume shrank (`det`)
  (`evalSet`, `volAt`; `solve` also uses the reach for the slosh's length and depth). Round, both are exactly 1 and
  every number comes out as before. The wave grid's "which cells are inside the body" test undoes the squash first.
  Lying down he is thinner, so the height he rests at is worked out again when Flat changes (`liftTable`).
- **Drawing:** the squash is in both vertex shaders (`SQZ_GLSL`: positions squashed about the tube's axis or the
  ball's centre, normals by the inverse so the light stays right), and the "inside this tube or ball?" check undoes
  it (`UNSQ_GLSL`). Two more per-vertex inputs: tubes now use 11 of the iPhone's 16, balls 9. The shadow gets wider
  and thinner too.
- **The water holds him open** (`flatMax`): Flat stops where his room is just his water plus 0.5% of his round room
  as air (a part with no air at all is P2-h). The thumb stops there. With the starting 45% (81.8 L) the Capsule stops
  at 0.724 (room 82.7 L). Fully flat he holds 11.4 L, so with less water than that he goes fully flat.
- **Pouring while flat** (`fillMax`): the Water slider only pours what fits; its thumb stops too.
- **Air, for now:** it goes out as he flattens and comes back as he rounds, as if a valve were open (`flatStep`), so
  water + air = what the skin holds at that flatness. Valves and sealed air are P2-c; squeezed air is P2-k.
- **The bowl's reach** (`W.D2`, 30 from the middle) now widens with the body. Found while checking pictures: a body
  wider than 30 showed a flat rim of the bowl past it, as a dark patch near the far wall mid-flip.
- Readout, on the Capsule: "flat 0.72 1.49x wide 0.30x thick" and "room 82.7 L now, slack 54%".
  `LAB.amounts()` gains `now` and `slack`, and per part `flat` and `now`.

**Checked:**
- **Flat 0 is the same as before.** `lab.py --against` a run of the lab as attached: the toy's and the Capsule's
  Test runs both differ by 0 (417 pictures). Pictures (test browser with three.js, paused and drawn once): the toy,
  the Capsule and the Capsule mid-jump are pixel-identical to the lab as attached (readout hidden, as it gains two
  lines on the Capsule).
- **Dragging Flat** from 0 to 0.6 right after a sudden stop from a run: water constant to six decimals of a litre
  (81.823050 L), the level rises from 49 to 83 and settles flat; water + air = the room at his flatness at every
  step. A hard shake at 0.6: water constant, settles flat.
- **Test run at Flat 0.5:** no bad numbers, water constant, settles flat (tilt 0.000 degrees, waves 0.000).
- The limits: asked for 1 with 45% water he stops at 0.724; Water to 1 while flat pours nothing; with 5% water he
  goes fully flat; back to 0 the air comes back (water + air = room). The toy's Flat is off and nothing flattens.
- `lab.py`: 35 checks, 0 failures; on the lab as attached, 0 failures (the Flat checks are skipped there).
- By eye (test browser): front, side and three-quarter views at 0, 0.5 and 0.72; sloshing after a stop; mid-flip;
  spinning. The surface still cuts cleanly at the walls.

**Found on the way, not changed:** mid-flip (nearly weightless, just after the flip's jump) the landing bowl shows as
fins poking up out of the surface. It is already there in the lab as attached, at Flat 0. P2-i reworks the landing
water; worth a look then.

**Limits:** the squash is exact for the Capsule, whose parts all sit on one up-and-down line. On a limb that points
sideways, "front to back in his own directions" isn't across the limb, so P2-c gives each part its own directions
(and the tail and muzzle their side-to-side ones). The air leaving and coming back is a stand-in until valves.

**`lab.py`:** new checks (above); `--save` now writes the toy's and the Capsule's Test runs; `--against` still reads
a file saved before (toy only).

**Not done:** the iPhone review (frame rate at Flat 0, 0.5 and as flat as it goes); the "Pooltoy Water Lab"
artifact has not been republished.

**Next:** P3-0 (the user chose it before P2-c, 2026-11-13; built, section 8), then P2-c. Still welcome: the iPhone
frame rate with Flat.

---

## 8. Textured and imported (GLB) pooltoys: P3 (new, 2026-11-12; a plan, not built)

The user's question: what happens when a pooltoy has textures and painted textures, especially from a GLB import,
and is it on the roadmap?

**Was it on the roadmap?** Only in pieces, never joined up. The long-term goal says "water inside transparent,
rigged characters" and mentions "a simple inside shape that follows the bones". The rest of P1 covers water on
Mixmo's own tube characters. M1 to M3 import GLB models and make them copy the regular sergal. Nothing said how an
imported, textured model becomes a pooltoy: see-through skin, water, deflating. This section is that missing item.

**What the attached `Mixmo.html` has** (read in full, 2026-11-12): the GLB importer and "Copies his moves" (M1 to
M3), with each model drawn by its own materials and textures exactly as the file gives them. No pooltoy code: no
water, no see-through skin. It matches the roadmap's 2026-11-11 build.

### Why it is not automatic

The lab's toy and a GLB model are two different kinds of thing:

| | The lab's toy | A GLB model |
|---|---|---|
| Shape | about 20 tubes and 40 balls, pure maths | one skinned mesh, tens of thousands of triangles |
| Colour | one flat colour per part | textures laid on with a UV map |
| Water drawing | exact, because the shader knows each tube's and ball's formula | no formula: the shader only has triangles |

What carries over to a GLB model unchanged: the **amounts** (water, air, room, pressure), the **flatness numbers**,
joints, valves, limp limbs, the pile. What does not: the lab's **water drawing**, which needs the formulas.

### How each piece would work on a textured GLB model

- **See-through skin.** The same two-layer drawing as the lab (far wall, then near wall), using the model's own
  texture as the tint. Which areas are see-through comes from the texture: clear tinted vinyl where it is
  see-through, printed ink where it is solid, as on a real pooltoy. Carried in the texture's alpha, or a separate
  mask picture; with neither, one opacity slider for the whole skin, as the lab has now.
- **Water amounts.** A hidden inside shape of tubes and balls is fitted to the model's bones (this is the roadmap's
  "simple inside shape"). All the P2-a maths runs on it. Each part's real room is measured from the mesh.
- **Water drawing.** Drawn with the mesh itself: an inner copy cut at the water line, with the surface shown on the
  far inside wall (the usual "liquid in a bottle" game trick). Cheaper than the lab's method and close to it by eye,
  but not exact: where one limb overlaps another the surface can sit at the wrong depth. The waves and the bowl
  still work, since they only move the cut.
- **Flattening.** Each bone squashes its part of the mesh front to back and widens it. The skinning does the work,
  so it costs nothing extra per vertex. **The texture rides along with the skin**: as a part flattens and widens,
  the print on its sides turns to face the front, much as on real printed vinyl. Because the widening keeps the
  skin's length, the print is not stretched overall. Between round and flat it is slightly uneven round the part.
- **Painted details** (eyes, markings, seam lines painted into the texture) stay attached to the skin through
  squashing, flopping and the pile. Seams can simply be painted in; the seam puckers of P2-h then follow the
  painted line or the model's outline.
- **Wrinkles (P2-h).** Added as bumps on top of the model's own material. They change the light on the print, not
  the print itself.
- **Limp limbs and the pile.** A better fit than the tube toy: the model has real bones (the Baller Fox has 111,
  with a jaw, ears, an 11-bone tail), so flopping drives those bones.
- **Valves.** Marked in the file by name: an empty or bone called for example `valve_belly` and `valve_mouth`. A
  model with a jaw bone gets its mouth valve inside the jaw, as decided.
- **Cost on the iPhone: unknown.** The lab draws its toy five times per picture (far wall, water twice, near wall
  twice). The Baller Fox is 70,000 triangles, so that is 350,000 a picture plus the see-through overlap. It may be
  fine; it has to be measured, and lighter models may be needed.

### What this means for the P2 order

If the final pooltoy characters are GLB models, the tube-only shader work in P2-c to P2-h is the part at risk of
being built twice. The amounts, rules and controls are shared and are not at risk. So:

1. **P2-b as planned**, on the Capsule: it proves the flatten maths, which both kinds share.
2. **P3-0, a short trial (new, before P2-c):** one textured GLB model in the lab with a see-through skin, the
   hidden inside shape, water drawn with the mesh, and the Flat slider squashing its bones. Read the frame rate on
   the iPhone.
3. Then choose where P2-c to P2-h are built: on the tube toy, on GLB models, or the rules once with two drawers.

### P3 steps (outline)

- **P3-0** the trial above. **Built 2026-11-13** (below).
- **P3-a** see-through textured skin with a print mask; the inside shape fitted from the rig; room measured from
  the mesh.
- **P3-b** water drawn with the mesh, waves included; tuned against the lab's toy side by side.
- **P3-c** flattening through the bones; then each P2 step's GLB side as it is built (valves by name, limp bones,
  the pile, wrinkles on the material, patch sticker as a decal).
- **P3-d** in Mixmo: a pooltoy switch on an imported model's card, next to "Copies his moves".

### Settled with the user (2026-11-12)

- **"Painted textures"** = the printed and hand-painted designs on the skin (eyes, markings). Confirmed.
- **Both kinds of pooltoy**, and GLB models can be exported from inside the app. So the P2 rules (amounts,
  flatness, joints, valves, limp limbs, the pile) are built once, with two drawers: the tube drawer (the lab's
  toy) and the mesh drawer (GLB). Export of a tube-built pooltoy as a GLB belongs to Stage 6; the water itself
  can't travel in a GLB (the roadmap's plan for that is Blender's own fluid).
- **See-through areas in the textures:** not yet; future models will be built for it. Not needed for the trial
  (P3-0 uses one opacity slider for the whole skin). Needed from P3-a, where print and clear vinyl are told apart.
- **Test models:** the user attached `baller_fox_body.glb` and `female_sergal_body.glb` (not pooltoys, fine for
  testing). What is in them, read from the files:

  | | Baller Fox | Female sergal |
  |---|---|---|
  | Size | 7.5 MB | 24.4 MB |
  | Pieces | 3 (body, face, ears and tail) | 9 (body, skin, mouth, teeth, nails, jewels, hair...) |
  | Triangles | 69,954 | 63,649 |
  | Bones | 111, with a jaw bone | 107, tongue bones, no jaw bone |
  | Textures | three, 2048 px, no alpha | body 2048 px, no alpha; hair in grey |
  | See-through settings | none: every material fully solid | none: every material fully solid |

  - Neither carries any see-through information, as expected, so the trial's single opacity slider is the right
    start.
  - **The Baller Fox is the one for P3-0:** fewer pieces, a third of the download, clear colours, and a jaw bone to
    try the mouth valve on. Her three pieces overlap at the neck and tail root, which will show as doubled skin
    there once she is see-through.
  - **The Female sergal is the harder test for later:** teeth, tongue, mouth lining, jewels and hair are separate
    pieces inside or on her head. Through a see-through skin they would all be visible, like things left inside a
    balloon. Useful for deciding what a pooltoy model must not contain (or which pieces the app should hide).
  - A model made as a pooltoy should be one closed skin with nothing inside it.

### P3-0 built: a GLB model as the pooltoy, in the lab (2026-11-13)

The user chose the trial before P2-c and attached `baller_fox_body.glb`, `female_sergal_body.glb` and `Mixmo.html`
(for its working GLB reader). Files: `pooltoy-water-lab.html` (changed), `lab.py` (`--glb`).

**How to try it:** Look > **Choose a .glb file** (on iPhone the picker shows every file; the lab checks the file
starts with "glTF"), then Body > **GLB model**. Nothing is uploaded and it isn't kept: a reload forgets it.

**What was built:**
- **Loading**, as Mixmo does: three.js's GLB reader from jsDelivr (same version, so one copy of three.js), the file
  checked by its first bytes, messages in the panel for offline, not-a-GLB and unreadable files. The rig is read
  with Mixmo's matcher (`MPRESETS`, `mdlRig`, `mdlGuess`, `boneKey`, copied over): Baller Fox and Female sergal are
  recognised; other rigs are guessed from their bone names; no rig gives one upright tube through the middle.
- **Baked rest pose** (`glbBake`): every vertex where the rest pose puts it (skinned through its bones), scaled to
  150 tall (`GLB_H`), standing on the ground, centred under the hips, turned round if the tail points forwards.
- **Seven containers**, as the toy: each vertex goes with its strongest bone; from the neck up is the head, from
  each upper arm / thigh down that limb, the tail the tail, the rest the body.
- **The hidden inside shape** fitted to the bones: per container a chain of points along its bones (body: pelvis,
  hips, spine, chest, neck; head: neck, head, skull middle, muzzle, with a branch to the top of the skull; arms and
  legs: joint to joint plus a tip found from the mesh; the tail along its 11 bones plus a tip). Radii: the middle
  distance from each stretch to its container's skin (the head's from its skull and jaw only, with a higher share,
  because the mouth and eye sockets sit nearer the middle). Openings at the joints, as on the toy. It is the same
  kind of tubes and balls as the toy, so all the water maths runs unchanged on it: real room (`measure`), levels,
  flows through the joints, waves, Water and Flat.
- **Drawn with the model's own mesh** (`glbMeshes`, `MESH_VS`, `MSKIN_FS`): each piece in the lab's five passes
  (far wall, water front, water back, near wall depth, near wall colour), the skin tinted by the model's own
  texture, with the Skin opacity slider for the whole skin. The water is the mesh pushed in by the skin's
  thickness, cut per pixel at its container's surface (each vertex looks its container's surface up); through the
  cut, the surface is drawn at its true depth (the lab's `WATER_BACK`, with every spot counting as inside). Textures
  are read as plain numbers, as the lab's colours are.
- **Flat** works on the model: each vertex is squashed round the nearest point of its part's inside shape, front to
  back, and widened across; a stretch that points front to back (the tail, the muzzle) goes flat side to side
  instead. Each part goes as flat as its own water lets it (with 10% water: empty parts fully flat, the legs holding
  the water at 0.82 to 0.90).
- **Pieces shown / hidden**: a row per piece of the file (the Female sergal's hair, teeth, mouth...), to judge what a
  pooltoy model must not contain.
- Readout: "model 69,954 tri x 5 passes".

**Fitted rooms** (lab units, so "litres" are at 150 tall):

| | Body | Head | Each arm | Each leg | Tail | All |
|---|---|---|---|---|---|---|
| Baller Fox | 10.4 L | 2.4 | 0.4 | 15.1 | 64.2 | 108.2 L |
| Female sergal | 22.8 L | 4.8 | 1.1 | 9.5 | 7.3 | 56.1 L |

The fox is slim with thin T-pose arms and a huge fluffy tail, which really is most of her inside.

**Checked:**
- The toy and the Capsule are unchanged: `lab.py --against` the P2-b lab, toy and Capsule Test runs differ by 0;
  pictures pixel-identical (toy; Capsule at Flat 0.5).
- `lab.py --glb` with each model: loads (fox 2.4 s, Female sergal 10 s in the test browser, including handing the
  file over), every container has room, 45% water poured exactly, Test run and hard shake with the water constant
  and settling flat, 10% water at Flat 1 constant with each part as flat as its water allows, back to round water +
  air = room, no page errors. The water's maths costs 0.20 ms a picture for the fox, the same as for the toy.
- By eye (test browser): standing, after a sudden stop from a run, mid-flip, after flipping back (water trapped in
  the arms, as on the toy), Flat 1 from the front (wider) and the side (thin; the tail flat side to side).

**What the trial shows (to judge on the iPhone):**
- The look reads: a textured see-through fox with water in her legs and tail, the water line cut cleanly across the
  mesh when she stands, sloshing after a stop.
- **Ragged where the mesh has fur spikes or inner layers** (chest fluff, tail fluff): the water cut shows through
  them, most visibly mid-flip. A model made as a pooltoy (one closed skin, nothing inside) avoids this.
- **Where two containers meet** the surface is blended over one row of triangles (each vertex carries its own
  container), so the step between, say, the body and a leg is soft rather than exact.
- **Ears, fingers, hair** have no inside shape (they hold no water), but the mesh there is still cut by its
  container's surface, so water can show in an ear when she is upside down.
- **Flat** squashes the drawing round each vertex's own stretch, but the water maths uses one direction per
  container: on the head (muzzle side to side, skull front to back) the water level is approximate.
- She stands still in her rest pose (moved as one piece by the lab's moves). Bones moving is P3-c.
- Pouring from empty fills the low parts first, one at a time (as on the toy), so with little water one leg fills
  before the other.
- **Cost on the iPhone: not measured yet.** Five passes of 70,000 triangles is 350,000 a picture (the toy is about
  40,000). The test browser draws in software, so its frame rate says nothing.

**To read on the iPhone:** load `baller_fox_body.glb` from Files, choose Body > GLB model, press Test run, read the
fps; then Flat 1 with 10% water. If it is slow: fewer passes for the mesh (the near wall's depth pass could be
dropped for a model whose pieces don't overlap), or a lighter model.

**Then the choice from "What this means for the P2 order":** build P2-c to P2-h on the tube toy, on GLB models, or
the rules once with two drawers (the user's earlier answer was both kinds, so two drawers).
