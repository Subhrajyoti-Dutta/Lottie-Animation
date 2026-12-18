# Style guide

Status: **locked 2026-12-18** (palette, fonts, characters).
Source of truth for values: `docs/previews/phase1/src/cast.mjs` (moves to
`shared/brand/palette.ts` in Phase 2). Previews: `docs/previews/phase1/final-*.png`.

## 1. Palette

| Role | Hex |
|---|---|
| Navy (background) | `#0F1630` |
| Grid lines | `#1C2547` |
| Deep (shadows, shade mixing) | `#070B1C` |
| Ink (pupils, mouths, brows) | `#121831` |
| Paper (text, eye whites, gloves, socks, shoes) | `#F6F2E9` |
| Flamingo | `#FF5FA8` |
| Tangerine | `#FF7F2A` |
| Grape | `#8E5BFF` |
| Aqua Mint | `#2ED8B6` |
| Lemon | `#FFCB2E` |
| Cobalt | `#3D7BFF` |
| Blush | `#FF5C8A` at 55% |
| Tongue | `#FF8FC8` |

Derived tones (computed, never picked by hand):
- Inner shade = body colour mixed 30% toward Deep.
- Limbs = body colour mixed 60% toward Deep.
- Body gradient far side = body colour mixed 22% toward Deep.

These colours are our own values. They were not sampled from any reference.

## 2. Fonts (locked)

| Use | Font | Weights | Licence |
|---|---|---|---|
| Headings, hooks, big numbers, names | Fredoka | 600 | SIL OFL 1.1 |
| Body text, labels, subtitles, sources | Inter | 400, 500, 600 | SIL OFL 1.1 |

Both are loaded from `@fontsource/*` packages so renders work offline.
Counters use fixed-width digit boxes, so Fredoka's number widths never jitter.

## 3. Light and depth

- Light comes from the **top-right**.
- **Inner shade:** flat crescent on the bottom-left (lit body shifted 14 units
  up-right over a shade-coloured copy).
- **Body gradient:** static, horizontal; base colour on the lit right side,
  darkening smoothly to the left. Never brighter than the base colour.
- **Ground shadow:** flat ellipse in Deep at 75%, offset left, plus a soft
  static radial "cast" shadow further left.
- No outlines, no moving gradients, no blur, no 3D.

## 4. Background (built in Phase 4)

- Navy base, 48 px grid in Grid colour, drifting very slowly.
- About 20 to 30 small Paper particles at 12 to 37% opacity.
- 2 soft wave-shaped parallax layers moving at different speeds.
