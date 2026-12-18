# Style guide (DRAFT, Phase 1)

Status: **waiting for choices.** Options are shown below; once picked, the
unused options are removed and the final values move to `shared/brand/palette.ts`.
Preview images: `docs/previews/phase1/`.

## 1. Palette (pick one)

Every palette shares the same structure: a dark navy base, 5 support tones and
6 character colours. Inner shade for any colour = that colour mixed 30% toward
"Deep". All character colours have at least 4.5:1 contrast against the navy
background (WCAG ratio, computed in `docs/previews/phase1/src/palettes.mjs`).

| Role | A. Candy Pop | B. Night Arcade | C. Print Shop |
|---|---|---|---|
| Navy (background) | `#0F1630` | `#121638` | `#14213D` |
| Grid lines | `#1C2547` | `#1F2552` | `#1F2E50` |
| Deep (ground shadow) | `#070B1C` | `#080A20` | `#0A1226` |
| Ink (pupils, mouths, brows) | `#121831` | `#13163A` | `#16213B` |
| Paper (text, eye whites) | `#F6F2E9` | `#FFF4EC` | `#F3EAD7` |
| Colour 1 | Sun `#FFC83D` | Tangerine `#FF8A2B` | Mustard `#F2B544` |
| Colour 2 | Coral `#FF6B5E` | Hot Pink `#FF4F8B` | Tomato `#EE5A3F` |
| Colour 3 | Teal `#22C7B5` | Gold `#FFD53D` | Sage `#8DCBA0` |
| Colour 4 | Sky `#4FA3F7` | Aqua `#2FE0D2` | Powder `#7DB8EA` |
| Colour 5 | Lilac `#B08CFF` | Violet `#9D7BFF` | Rose `#F49AB4` |
| Colour 6 | Mint `#8BE58F` | Lime `#C3F25A` | Sand `#E7D3A8` |

Contrast of each character colour on navy:
- A: 11.5, 6.4, 8.4, 6.7, 6.8, 11.6
- B: 7.5, 5.6, 12.4, 10.6, 5.6, 13.5
- C: 8.7, 4.7, 8.5, 7.5, 7.7, 10.9

## 2. Fonts (pick one pairing)

| | Heading (bold, rounded) | Body (clean) | Licence |
|---|---|---|---|
| Pairing 1 | Fredoka 600 | Inter 400/600 | SIL Open Font License 1.1 (both) |
| Pairing 2 | Baloo 2 800 | DM Sans 400/700 | SIL Open Font License 1.1 (both) |

All four are on Google Fonts and free for commercial use, including in videos
and thumbnails. Fonts will be loaded from `@fontsource/*` packages so renders
work offline.

## 3. Fake depth (fixed)

- Light always comes from the **top-left**.
- **Inner shade:** a copy of the shape in the shade colour, with the lit body
  drawn on top shifted 11 px up-left (at 260 px character height). Result: a
  flat crescent on the bottom-right. Same rule for characters, objects, bars.
- **Ground shadow:** flat ellipse in "Deep" at 75% opacity, under anything
  standing on the ground. Never blurred.
- **Not allowed:** outlines, gradients, glows, blur, real lighting, 3D.

## 4. Background (fixed, built in Phase 4)

- Navy base, grid of 48 px squares in "Grid" colour, drifting very slowly.
- About 20 to 30 small particles in "Paper" at 12 to 37% opacity.
- 2 soft wave-shaped parallax layers (navy lightened 3.5% and 6.5%), moving at
  different speeds when the camera pans.
