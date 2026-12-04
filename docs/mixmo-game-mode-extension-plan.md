# Mixmo Game Mode Extension Plan

Status: planning only, no code yet. Last updated 2026-11-21.

## Context

There will be two games:

1. **The open-world game** - Tidewater's island, Web Ocean offshore and Abyssal Garden's depths as one seamless world, where Mixmo characters are playable. Planned separately.
2. **The Mixmo game mode (this plan)** - a smaller game that lives inside the Mixmo app itself.

## What it is

A **sandbox playground for testing characters**. You can play as any Mixmo character made so far, and as any made in the future.

**Theming:** matches the overall Mixmo app look. It's stylized, not the realism of the open world.

## Areas and mechanics

### 1. River crossing
- A river with **crocodiles** in the water.
- **Monkey bars** across the river: tests grabbing, hanging and swinging.

### 2. Light-cycle maze
- A Tron-style light-cycle themed maze.
- **The centaur's extended back is the trail wall itself.** As the centaur moves, its stretched body forms the wall behind it.

### 3. Canyon crossing (Grand Canyon styled)
- Layered red/orange rock bands, mesas and a river far below, stylized in Mixmo's theme. Suits sunset lighting.
- The centaur can **stretch its back to bridge the canyon**.

## Centaur stretch mechanic

**During gameplay, it's automatic:**
- When the centaur reaches a **cliff edge**, or a **marked bridge spot**, it stretches itself over the gap on its own.
- It **searches for the opposite edge** of the cliff across the valley and reaches for it.
- Marked bridge spots are placed on the map. They are **invisible during gameplay** and **visible in dev mode**.

**In Mixmo animation mode, it's manual:**
- The stretch is done by **dragging**, the same way the sergal can be separated today.

**Feel:**
- **Sag and wobble:** the long body droops in the middle like a rope bridge. The longer the stretch, the more it sags, so long crossings feel tense and fun.

## Living bridge and co-op

- **Other characters can walk across the stretched centaur** like a living bridge. This makes the centaur a co-op puzzle tool.

### Single-player co-op

**1. Character switching (tag-team)**
- You control one character at a time and can switch at any moment.
- Example: the centaur bridges the canyon, you switch to the sergal and walk it across, then switch back.
- This fits the goal of playing as every Mixmo character.

**2. Companion AI (behavior tree)** for the characters you're not controlling. Each one checks these priorities top to bottom every tick:
1. **Danger?** A crocodile is near, or the edge is too close: back away or climb.
2. **Given an order?** Carry it out.
3. **Bridge available?** If the centaur is stretched across and the player has crossed, follow across it.
4. **Otherwise:** follow the player at a comfortable distance, or idle with personality (sniffing around, looking at things).

**Commands** let you direct companions without switching: tap a companion and choose **Stay**, **Follow**, or **Bridge here** (centaur). The centaur can also notice when the group is stuck at a gap and offer to bridge.

**Dev mode** shows each companion's current behavior branch above its head (e.g. "following", "crossing bridge"), so it's clear why it's acting that way.

## Shared with the open-world game

Build these once and use them in both games:
- **Character format:** one Mixmo character export (mesh, rig, gait settings) that loads in both games.
- **Touch controls and camera:** one control scheme.
- **Water interaction:** the playground river uses a simplified, stylized water whose floating, splashing and swimming logic carries over to the open world.
- **Climbing and hanging:** the monkey bars prototype grab-and-swing, which can later be reused for climbing the pier or rigging in the open world.
- **Companion AI:** the same behavior tree setup later lets companions swim with you to the Abyssal spot or ride in the boat.

## Open questions
- How far can the centaur stretch before it fails (maximum span), and what happens past the limit?
- Order of building: playground, river crossing, maze, then canyon?
