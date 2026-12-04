# GLB pooltoys: the rest of the import path, P3-a to P3-e (plan, 2026-11-13)

This expands "P3 steps (outline)" in `pooltoy-deflate-plan.md` (section 8). P3-0, the trial, is built. Nothing below
is built yet. Sizes are estimates. Each step has what gets built, how to tell it is done, and what it waits for.

## 0. Where it stands (2026-11-13)

Built in P3-0, plus today's fixes in the Pooltoy Water Lab:
- A .glb loads (Mixmo's rig matcher), is baked in its rest pose and split into seven containers. A hidden inside
  shape of tubes along the bones does the water maths. The model's own mesh draws the skin and the water, and Flat
  squashes it.
- **Textures load in every place tested**, including the chat preview: each picture is decoded straight from its
  bytes with `createImageBitmap(Blob)`. See `glb-texture-compat.md`: `blob:` and fetching `data:` both fail in the
  preview, so neither may be relied on.
- **One container per triangle**, so the step at a joint (thigh vs body) is exact instead of a blended band.
- **The surface is trimmed to the model's real skin**: a front-wall pass records the nearest inner wall and its part
  on each pixel. The mesh is now drawn **six times a picture** (it was five).
- iPhone, fox, before the sixth pass: 45 to 56 fps (screenshots, 2026-11-13). Needs reading again.

What P3-0 showed still needs work:
1. **Rooms and levels come from the tubes, not the mesh.** The tubes use the middle distance to the skin, so they're
   thinner than the model. A leg can read 96% full while the water in the mesh sits well below its top, and how much
   a part holds is only roughly its real size.
2. **Ragged where the mesh has fur spikes or inner layers**: the water copy is the mesh pushed in by the skin's
   thickness, which folds over itself at spikes.
3. **Ears, fingers and hair hold no water, but they're still cut** by their container's surface, so water can show
   in an ear upside down.
4. **Flat's water maths uses one direction per container**: approximate on the head (muzzle side to side, skull
   front to back).
5. **Rest pose only**: the model moves as one rigid piece.
6. **Inner pieces show through** (the Female sergal's teeth, tongue, hair): the "Pieces" rows only hide them by hand.

## 1. The order at a glance

| Step | What | Size | Waits for |
|---|---|---|---|
| P3-a | Inside shape from the mesh: rooms and levels that match the model | medium to large | nothing |
| P3-b | Water drawing cleanup: no-water areas, fur, a water-from-balls trial | medium | P3-a |
| P3-c | Bones move: skinning on the graphics chip, the inside shape follows | large | P3-a |
| P3-c+ | Each P2 step's GLB side as it is built (valves, limp bones, pile...) | with each P2 step | P3-c, that P2 step |
| P3-m | Print mask and the pooltoy model rules (one closed skin, names) | small to medium | nothing |
| P3-d | Into Mixmo: a pooltoy switch on an imported model's card | medium | P3-c |
| P3-e | Export a pooltoy GLB from the app (skin, materials, valves; no water) | medium | P3-d; Stage 6 |

P3-m doesn't depend on the others and can go any time. Your rule from 2026-11-12 stands: the P2 rules are built once,
with two drawers (tube toy and GLB). So P2-c can come before or after P3-a and P3-b, but **P3-c should come before
P2-e** (limp joints), because limp limbs on a GLB model *are* its bones moving.

## 2. The steps

### P3-a: an inside shape that matches the mesh (medium to large)

The idea: stop guessing the inside from the bones; **measure it from the mesh**, then fill it with balls.

What gets built:
- **The mesh's real inside.** The rest-pose mesh is laid on a grid (about 1 cm, as `measure` does), and each cell
  is tested for being inside the skin: count how many times a line from it crosses the mesh. Each inside cell goes
  to the part of its nearest triangle (the triangle's part, `wid`). So each part's room is the model's real room.
- **Balls packed into each part.** Greedy: the biggest ball that fits in the part, then the next biggest in what's
  left, until about 95% of the room is covered (a few dozen to a hundred or so per model). Each ball is attached to
  the bone nearest its centre, ready for P3-c. Openings stay at the joints, as now.
- The water maths runs on these balls unchanged (levels, flows, waves, Water, Flat). It is the same kind of shape as
  the toy's, so nothing in the water code changes.
- **Flat per ball** (fixes problem 4): each ball squashes along its own directions, taken from the triangles round
  it, so a muzzle goes flat side to side and the skull front to back, inside one container.
- **Parts that hold no water** (fixes problem 3): ears, fingers, hair and other thin bits whose cells are too few or
  too thin get no balls; their triangles get "no container" and are never cut. Settable per piece (a third choice
  next to Shown / Hidden: "Solid").
- Readout and `lab.py --glb`: room per part from the mesh, how much of it the balls cover, and the ball count.

How long it takes on the iPhone matters: the fox has 70,000 triangles. The grid test runs once per model, at load.
Aim for under 2 seconds on the phone, with a "Measuring..." message; if it is slower, a coarser grid (2 cm) first.

Done when:
- Rooms match the mesh to within a few percent (checked against a voxel count in the test browser).
- Standing with 45% water, the water line drawn on the mesh is level and at the height the maths says (no more
  "96% full" legs with water far below their top).
- Toy and Capsule unchanged (`lab.py --against`, pixel compare).
- Load time on the iPhone, fox and Female sergal, written down.

### P3-b: water drawing cleanup, and a trial (medium)

What gets built:
- **No-water triangles** (from P3-a) skip the water passes.
- **Fur and spikes** (problem 2). Two options to try, side by side on a switch:
  - **A. Water from the mesh, smoothed:** the water copy is pushed in along smoothed normals (averaged over
    neighbours), and clamped so it can't pass the inside shape. Keeps today's look; cheapest.
  - **B. Water from the balls:** the water is drawn as the packed balls with the lab's exact shaders (`IN_BALL`),
    clipped to inside the skin with the front-wall pass. Exact and smooth whatever the fur does, and it reuses the
    tube toy's drawer. Its walls are a little bumpy where the balls don't fill the mesh, and it is one more set of
    draws.
  - Pick by eye and by iPhone fps.
- **Side by side with the tube toy:** Test run on both, compared by eye (slosh after a stop, flip, spin).
- **Fewer passes, if the fps is low:** the near wall's depth pass (pass 5) can be dropped on a model whose pieces
  don't overlap, and the front-wall pass can share its work. Back to five or four.

Done when:
- No water shows in ears or hair when he is upside down.
- The fox's chest and tail fluff don't show ragged water at the cut (A or B, whichever is picked).
- iPhone fps with the fox: 50 or better in Test run, or the cuts above are made.

### P3-c: the bones move (large)

What gets built:
- **Skinning on the graphics chip:** the mesh drawer (`MESH_VS`) gets three.js's skinning (bone weights and a bone
  texture), with Flat's squash applied after skinning. The squash's anchor (`axp`) is stored in its bone's space so
  it moves with the bone. Inputs per vertex: 10 of the iPhone's 16.
- **The inside balls follow their bones** each frame, so the water maths sees the posed model (as the toy's tubes do
  today).
- **What moves him**, three sources, chosen in the panel:
  1. **The lab's own moves:** walk, run, turns, jump, flip, as the toy does, applied to the rig's hips, legs, arms
     and tail (using Mixmo's matched bone names).
  2. **The file's own animations**, if it has any (played by name).
  3. **Mixmo's "Copies his moves"** comes in P3-d.
- The front-wall pass and the one-part-per-triangle split keep working unchanged (they are per pixel and per
  triangle).

Done when:
- Walk and run: the water sloshes inside the moving legs and tail, cut cleanly at every frame.
- A flip: water runs from the legs, through the body, into the head, as on the toy.
- Water amount constant through the Test run (`lab.py --glb`).
- iPhone fps written down.

### P3-c+: each P2 step's GLB side

Built alongside each P2 step, so the rules exist once:
- **P2-c valves and Press him:** valves found by name in the file (an empty or bone called `valve_belly`,
  `valve_mouth`); on a rig with a jaw bone, the mouth valve sits inside the jaw. Fallback: belly at the front of
  the body, mouth at the front of the head. Pressing uses the same ray onto the mesh as the camera.
- **P2-d openings pinch** from how far each joint is bent (the real bone angles).
- **P2-e limp joints:** the folding bones are the real ones. The ears (2 x 4 bones on the fox), the 11-bone tail and
  the arms flop as spring chains, the roadmap's spring-bone idea, now with water weight.
- **P2-f the pile:** the bones settle onto the ground and onto each other, stacking by height, as planned for the toy.
- **P2-g patch sticker:** a decal pressed onto the mesh at the pop.
- **P2-h wrinkles:** bumps in the skin's lighting (`MSKIN_FS`), on top of the print.
- **P2-i splash, P2-k overpressure:** rules only, no GLB-specific drawing.

### P3-m: print mask and the pooltoy model rules (small to medium)

What gets built:
- **Clear vinyl vs printed ink**, from one of three sources in this order: the texture's alpha; a material name
  (`vinyl` = see-through, anything else = printed); or the Skin opacity slider for the whole model (today). Printed
  areas are drawn solid and hide the water behind them, as on a real pooltoy.
- **A model check at load**, in the panel: holes in the skin (edges used by one triangle only), pieces inside other
  pieces, the triangle count against the iPhone budget, and texture formats. Pieces found inside the skin are
  hidden by default (the Female sergal's teeth and tongue).
- **A short "Making a pooltoy model" note** for Blender, from what is known:
  - one closed skin, nothing inside it; fur and spikes as painted texture, not geometry;
  - triangle budget for the iPhone: whatever P3-b measures (a guess: 20,000 to 30,000);
  - textures PNG or JPEG, up to 2048 px. **No KTX2 and no Draco**: they need Web Workers, which the chat preview
    blocks (`glb-texture-compat.md`);
  - bone names Mixmo recognises, or one of its presets;
  - valve empties `valve_belly` / `valve_mouth`; a jaw bone if the mouth should open;
  - see-through areas in the texture's alpha, or a `vinyl` material.

Done when: the fox and the Female sergal each load with a correct report, and a test model made to the note loads
with no warnings.

### P3-d: into Mixmo (medium)

What gets built:
- A **Pooltoy** switch on an imported model's card, next to "Copies his moves": see-through skin, the water, Flat
  and every P2 control the lab has by then.
- The lab's GLB pooltoy code becomes one block both files share: bake, inside shape, mesh drawer, water maths. It is
  kept in step the way Mixmo and the lab already share the rig matcher.
- **Mixmo's GLB reader gets today's texture fix** (`createImageBitmap` from bytes), or its textures will fail in the
  chat preview too.
- "Copies his moves" drives the bones, so the water follows Mixmo's animations (the third motion source in P3-c).

Done when: an imported fox in Mixmo copies the sergal's walk with water sloshing inside, in the chat preview and in
the published artifact.

### P3-e: export a pooltoy GLB (medium; part of Stage 6)

- Export the model with its skin, materials (print mask included), bones and valve empties, so it loads back as a
  pooltoy.
- The water itself can't travel in a GLB. As already decided, renders with real water go through Blender's fluid.
- In the chat preview downloads are blocked; in published artifacts a .glb has to be inside a .zip (artifact
  downloads allow only some file types); TryIt can save the .glb as it is.

## 3. Questions for you

1. **P3-a's packed balls instead of tubes along the bones:** OK to go ahead? It is the change that makes the water
   line match the model.
2. **P3-b: water from the mesh (A) or from the balls (B)?** I'd build both on a switch and let you pick on the phone.
3. **What should move him first in P3-c:** the lab's own moves (my suggestion: no extra files needed), or the file's
   own animations?
4. **Order with P2-c**, which was next: P3-a and P3-b first (they fix what you saw today), or P2-c first?
5. **Your iPhone fps with the fox now that the mesh is drawn six times.** It decides how much of P3-b's pass-cutting
   is needed.
