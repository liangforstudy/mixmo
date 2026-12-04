# Robot Flip button → old Over (slow) / front handspring (fast) — plan, rev 15 (2026-11-13)

## Decisions so far
- **Front walkover is out** (user, 11:29). The slow Flip keeps the **old animation**: the original Over (planted drop onto six, then rise over the front paws onto the other end, back legs together). No polishing of it.
- **Fast Flip = front handspring.** It swaps ends: he lands on the other end's three legs (paw colours swap).
- **From Run on all six:** the handspring lands back on six and he keeps running on six; the ends swap jobs (driver ↔ backpedal).
- **"Fast"** = the speedometer at or above the threshold (default 100 u/s).
- **Slower for Dinosaur and Kangaroo:** `HSP.by = {dino:1.4, roo:1.4}` s, others `HSP.len = 0.9` s.
- **Lesson from the reverted split:** legs move together as one shape, never as separate kicks.
- **User review 12:03:** level head on dino/roo, tripod hands, hind-leg push-off like a dog or horse. Done in rev 12.
- **User bug 12:57:** on Run on six, the red feet lifted at about frame 32 (push-off) and the black feet came down too fast. Fixed in rev 15: lying runs take **no flight**. The body keeps turning over the planted hands until the trailing feet land in front (`F.Pt = 0.85`, angle 0.93π there); the hands, now the back feet, hand over to the gait 0.86–1 (`springHold(t,F,early)`). Limbs whose partner isn't a standing leg (a raised tail or head) still let go early.

## Done (published)
- **Speedometer**, chooser, run6 fix, ceiling refusal, Game guard, Flip queue.
- **Stages A–D:** timeline; body path (`springAng`, `springPath`, pivot about the held leading end); hands (`springHold`, tripod at partner rest spots, `PAWH = 4.4`); hind-leg push → kick → tuck → landing (`F.tp`, `springTuck`); partner roles and level head (`dRole/dW`, `hFw/hUp`); per-limb floor guard; turns/Spin refused during it; Flip queues during a turn and is refused while spinning.
- **Stage E — checks:**
  - Project tests: golden.py 470 / golden2.py 944 poses, 0 changed (nothing re-recorded); full.py 0 failures (bones 0.00%, slide 0.036; its Over expectation updated so run6 stays run6); rewind.py clean; t/regress.py: only sergal/idle differs (differs from itself too); t/check.py: slow Over's rise numbers identical to the original upload. New kept test `t/handspring.py`. All re-run after the rev 15 fix: still clean.
  - 3D (three.js loaded from jsDelivr): every skin (boxes, sergal, dinosaur, kangaroo) on Run on six, Dinosaur and Kangaroo in their own skins, and Run with the sergal skin. No errors, no bone fixes, heads level on top at the end.
  - Pose cost during a handspring: about 1.1 ms a frame against 0.9 while running (test browser).
  - Imported models only copy the regular sergal, so the robot's Flip doesn't reach them.

## Known gaps / still to do
- Not checked: the iPhone frame rate.
- Dinosaur dips about 1.5 for 2 frames; other modes ≤ 1.4 at paw-block corners.
- Stepping frame by frame through the start of an old Over still uses the older blended rise.
- The old Over's 2026-11-11 bugs (kangaroo drop, Over from a lying run) only show up if the threshold is set above those animations' speeds.
