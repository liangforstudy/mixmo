# Robot Ceiling move — plan (2026-11-13)

## The user's decisions
1. **Up, gecko-style** (13:49): he jumps, and whichever feet are nearest the ceiling grab it first. **Done (stage 2).**
2. **Down: both** (13:49) a cat-style drop **and** a swing down, offered as a choice. **Done (stage 3).** Float down stays as a third choice (15:46).
3. **Reach** (13:49): the ceiling can only be grabbed when it's within his jumping reach. **Done (stage 2).**
4. **Dinosaur / Kangaroo drop** (14:31, 14:38): drop and land on all fours or all six, rolling belly-down or not. **Done.**
5. **Body must move with the legs** (15:46): "the legs swap but the body didn't move accordingly". **Done (16:44).**
6. **Lying runs: end over end or roll belly-up** (20:43): "Both, with a toggle". **Done (20:59).**

## Stage 1 — no snaps (done, 14:20)
Limbs swing front-to-back (`FLIP.sns`); body tips by −2·lean (`tip`, `TB`); partner roles drawn past halfway; floor guard.

## Dinosaur / Kangaroo drop (done, 14:50)
`startFall(tgt, roll)` → `FLIP.kind="fall"`, 1.0 s, gravity for 62%, body-spring kick on touchdown; roll = half roll along the length (`rotZ`); no roll = tilt level the short way (`rotX`, `FLIP.a0`).

## Stage 2 — crouch, jump and grab; reach (done, 15:18)
Ceiling height (`CEILH`) and Jump height (`JUMPH`); `startCeil()`: in reach → jump and grab (`FLIP.jump`); out of reach → `FLIP.kind="jump"` and a message.

## Stage 3 — two ways down (done, 15:36)
"Leaving the ceiling": Cat drop (default) / Swing down / Float down (`CEILDOWN`).

## Hips stay on the body (done, 16:44)
Lying runs turn end over end with the hips riding the body (were sliding up to 53); upright modes' hips ride the body (were up to 73); drop hips kept on; older jerks fixed (`swingSag` continuity, `slerpBones`, `solveLegIK` keeps its best answer). Test: `t/ceiling_attach.py`.

## Roll belly-up toggle (done, 20:59)
Robot look, "Runs on 4, 5 or 6 legs, to and from the ceiling": End over end (default) / Roll belly-up (`CEILTURN`, `mixmoCeilTurn`, kept per move in `FLIP.roll`). Rolling: `rotZ` for the body, each limb takes over from the one beside it (`[0,2,1,3,5,4]`), bones swing about his length. Hips 11, body level, steps 17–44.

## Stage 4 — camera, queue, turns (done except the phone, 20:59)
- Camera follows how high his body really is (eased): the jump, the cat drop's fall, a jump that can't reach. ≤5 a frame.
- Ceiling queue (`CEILQ`): presses during a move or turn wait their turn (three presses: up, down, up); the button shows "+n".
- Turns / spin pressed during a ceiling up, down or out-of-reach jump wait (`TURNQ`) until he has hold of the ceiling or has landed (mid-move turns pulled hips off, up to 43). Turning / spinning while hanging already fine.
- Tests: `t/ceiling_stage4.py`, `t/ceiling_turns.py`. golden 0 / golden2 0 changed; full.py, rewind.py, t/handspring.py clean.
- Known (older): six-legged 180° swap ends dips up to 3.9 into flat ground.

## Next
- The user's phone check of the ceiling moves.
- Maybe: turns in mid-air instead of waiting, if the user wants them.
