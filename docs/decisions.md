# Design decisions

Newest first. Each entry: date, decision, why.

## 2026-12-18 - Phase 1 proposals made (pending choice)
- 3 palettes (A Candy Pop, B Night Arcade, C Print Shop), 2 font pairings
  (Fredoka + Inter, Baloo 2 + DM Sans), 3 eye styles, 2 limb colours.
- Fixed without options: no outlines; light from top-left; inner shade by
  offset copy of the body (works for any shape, cheap to render); flat
  unblurred ground shadows (blur is slow to render on a weak laptop).
- Eyelids are SVG masks rather than shapes drawn on top, to avoid thin
  anti-aliasing fringes around the eyes.
