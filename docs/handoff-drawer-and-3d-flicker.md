# Handoff: 3D resize flicker fix + collapsing drawer (for Mixmo)

Both were built and tested in the **Girafarig Mawile Recolor** artifact (claude.ai/artifact/5Y5TiQxHk4uZ4u7qXgjQAq) on 2026-11-15, and the user signed off on how they feel. Mixmo has the same flicker and a static 44px drawer, so this note explains how to carry both over. The Mixmo snippets below are adapted to Mixmo's ids (`#app`, `#top`, `#split`, `#bot`, `resize()`, `applySplit`) but **haven't been run in Mixmo yet**.

---

## 1. Model flickers while resizing

### Cause
`renderer.setSize(w, h)` resizes the WebGL canvas, and resizing a canvas **clears it**. Nothing is drawn again until the next animation frame, so for a moment the browser shows a blank canvas. That blank moment is the flicker. It happens on every resize: dragging the drawer, the drawer animating, the phone rotating, rows showing or hiding.

### Fix (one line)
Render straight after every `setSize`, inside the same handler:

```js
renderer.setSize(vw, vh);
renderer.render(scene, camera); // setSize clears the canvas: redraw now so it never shows a blank frame
```

- Put it **everywhere `setSize` is called**. In Mixmo that's the view-size code: the `resize()` used by the split divider, and the observer that "follows its own size". If post-processing or a composer is used, render through that instead.
- This is cheaper than keeping a copy of the last frame, because it draws one extra frame, only at the moment of a resize. Keeping a copy would mean reading back or copying a framebuffer, and you'd still have to stretch it until the next real frame.
- `preserveDrawingBuffer: true` does **not** fix it, because the canvas is cleared by the resize itself.
- Mixmo also has a built-in canvas renderer for when three.js can't load. If that has its own canvas, it needs the same redraw after it changes `canvas.width` / `canvas.height`.

---

## 2. Collapsing drawer (44px → 12px strip)

### Behaviour the user signed off on
- **Phone / touch layout only.** Desktop and side-by-side layouts keep their thin divider and never collapse. In the artifact that's `max-width: 760px`. In Mixmo, use "not `html.desk` and not `html.side`".
- **Starts collapsed** as a 12px strip.
- **Tapping anywhere outside** the drawer collapses it (a capture-phase `pointerdown` on `document`).
- **Tapping the strip** expands it. The strip keeps a **44px tap area** (an invisible `::after`, 16px above and below), so you can tap roughly where the bar used to be. Touching the strip also starts a drag straight away.
- **Centred:** the bar shrinks and grows around its own middle line. Collapsing moves its top edge down by (44 − 12) / 2 = **16px**. The viewer grows 16px and the content below moves up 16px, so there's no gap and the centre line doesn't move.
- **The grabber pill animates with the bar,** on the same curve and duration: 36×4px open, 28×3px collapsed.
- **Curves:**
  - **Collapse:** 0.42s, Windows 8 decelerate curve `cubic-bezier(.1,.9,.2,1)`. Fast start, long settle.
  - **Expand:** 0.25s, iOS sheet-style curve `cubic-bezier(.32,.72,0,1)`. Quick start, soft landing with no overshoot. The user first tried playing the Win8 curve in reverse over 0.42s and found it too slow.
- **No animation while dragging.** An `html.splitDrag` class turns transitions off, but it's only added on the first `pointermove`. **Don't add it on `pointerdown`**: if you do, a plain tap kills the expand animation, and the content below jumps instead of sliding. That was a real bug in the first version.
- **Keep the 3D view sized during the animation.** For about 480ms after toggling, re-fire the view resize every frame. With fix #1 in place, each of those resizes draws immediately.

### How the artifact does it (fixed positioning)
The artifact positions `#view`, `#split` and `#panel` with `position:fixed`, plus a CSS variable `--sp` for the split (the viewer's height, for example `46dvh`):

```css
@media (max-width: 760px) {
  #view  { height: var(--sp, 46dvh); }
  #split { top: var(--sp, 46dvh); height: 44px; cursor: row-resize; touch-action: none; }
  #panel { top: calc(var(--sp, 46dvh) + 44px); }

  /* expanding (the state you go TO decides the transition): iOS curve, 0.25s */
  #split, #view, #panel { transition: top .25s cubic-bezier(.32,.72,0,1), height .25s cubic-bezier(.32,.72,0,1); }
  /* collapsed: centred, 16px each side */
  html.mini #split { top: calc(var(--sp, 46dvh) + 16px); height: 12px; }
  html.mini #view  { height: calc(var(--sp, 46dvh) + 16px); }
  html.mini #panel { top: calc(var(--sp, 46dvh) + 28px); }
  /* collapsing: Win8 curve, 0.42s */
  html.mini #split, html.mini #view, html.mini #panel { transition-duration: .42s; transition-timing-function: cubic-bezier(.1,.9,.2,1); }

  html.mini #split::before { height: 3px; margin-top: -1.5px; width: 28px; margin-left: -14px; }
  html.mini #split::after  { content: ''; position: absolute; left: 0; right: 0; top: -16px; bottom: -16px; } /* 44px tap area */
  html.splitDrag #split, html.splitDrag #panel, html.splitDrag #view { transition: none; }
}
/* the grabber pill follows the same curves */
#split::before { transition: width .25s cubic-bezier(.32,.72,0,1), height .25s cubic-bezier(.32,.72,0,1), margin .25s cubic-bezier(.32,.72,0,1); }
html.mini #split::before { transition-duration: .42s; transition-timing-function: cubic-bezier(.1,.9,.2,1); }
```

```js
const sp = document.getElementById('split'), root = document.documentElement;
const kick = () => dispatchEvent(new Event('resize'));   // the 3D view follows its new size
let animT = 0;
const follow = () => { const t0 = performance.now(); animT = t0;
  const step = () => { if (animT !== t0) return; kick(); if (performance.now() - t0 < 480) requestAnimationFrame(step); };
  requestAnimationFrame(step); };
const setMini = on => { if (root.classList.contains('mini') === on) return; root.classList.toggle('mini', on); follow(); };
if (mobile()) root.classList.add('mini');                                  // start collapsed
document.addEventListener('pointerdown', e => { if (mobile() && !sp.contains(e.target)) setMini(true); }, true);
sp.addEventListener('pointerdown', e => { setMini(false); drag = true; sp.classList.add('dragging'); sp.setPointerCapture(e.pointerId); e.preventDefault(); });
sp.addEventListener('pointermove', e => { if (!drag) return; root.classList.add('splitDrag'); /* ...set split % (15-85) as before... */ });
const end = () => { if (!drag) return; drag = false; sp.classList.remove('dragging'); root.classList.remove('splitDrag'); /* save % to localStorage */ };
sp.addEventListener('pointerup', end); sp.addEventListener('pointercancel', end);
```

### Porting to Mixmo (flex layout)
Mixmo stacks the panes with flex: `#app` is a column, `#top` has a `%` height and max-height set by `applySplit`, `#split` is `flex: 0 0 44px`, and `#bot` has `flex: 1 1 auto`. Do the same centring with flex instead of `top`:

```css
/* touch layout only (Mixmo: not html.desk, not html.side) */
html:not(.desk):not(.side) #split { transition: flex-basis .25s cubic-bezier(.32,.72,0,1); }
html:not(.desk):not(.side) #top   { transition: height .25s cubic-bezier(.32,.72,0,1), max-height .25s cubic-bezier(.32,.72,0,1); }
html.mini:not(.desk):not(.side) #split { flex-basis: 12px; transition-duration: .42s; transition-timing-function: cubic-bezier(.1,.9,.2,1); }
html.mini:not(.desk):not(.side) #top   { transition-duration: .42s; transition-timing-function: cubic-bezier(.1,.9,.2,1); }
html.mini:not(.desk):not(.side) #split::after { content: ""; position: absolute; left: 0; right: 0; top: -16px; bottom: -16px; }
html.mini #split::before { width: 28px; height: 3px; margin: -1.5px 0 0 -14px; }
#split::before { transition: width .25s cubic-bezier(.32,.72,0,1), height .25s cubic-bezier(.32,.72,0,1), margin .25s cubic-bezier(.32,.72,0,1); }
html.mini #split::before { transition-duration: .42s; transition-timing-function: cubic-bezier(.1,.9,.2,1); }
html.splitDrag #split, html.splitDrag #top, html.splitDrag #split::before { transition: none; }
```

- **Centring in flex:** in mini mode `#top` must be **16px taller**: `calc(pct% + 16px)`. `#bot` (`flex:1`) then loses 16px from its top automatically. The easiest way is to have `setPct` write `top.style.height = top.style.maxHeight = mini ? \`calc(${p}% + 16px)\` : p + "%"` and call it again from `setMini`. Inline styles transition just like class styles.
- **Mixmo's own handlers:** in the existing split IIFE, call `setMini(false)` at the start of the `#split` `pointerdown`. Move the "dragging, no transitions" class to the first `pointermove`, and remove it in `end`.
- **Resizing during the animation:** Mixmo already follows the view's size with an observer, so the `follow()` loop may not be needed there. Either way, fix #1 must be in, or every animation frame flickers.
- **Haptics:** `#split` isn't a button, so it gets no haptic tick and doesn't interact with the `.hapOv` overlays.
- **Rewind:** taps on `#split` shouldn't count as a change in Mixmo's rewind (branch) check. Add `#split` to the ignore list if needed.

### Gotchas found while building it
- Expanding with the Win8 curve played backwards **felt slow**. Its start is nearly flat, so the bar barely moved for most of the 0.42s. Use the iOS curve for opening.
- The pill uses a pseudo-element with its own transition. If it's left on the default `ease`, it **races ahead of the bar** when expanding. Give it the same curves.
- A tap in the bottom 16px of the viewer, inside the collapsed strip's tap area, reopens the drawer instead of reaching the model. The user accepted this.

### Testing done (artifact, Playwright, 390×844 touch)
- At load the strip was 12px.
- Tapping the strip expanded it to 44px. Mid-animation, the bar, the pill and the content below were all partway, so they move together.
- The bar's centre line was at the same y in both states.
- Tapping the panel collapsed it back to 12px.
- Dragging still resizes, and the split % comes back after a reload.
- The flicker itself can't be seen in headless Chromium, so the user should check it on their iPhone.
