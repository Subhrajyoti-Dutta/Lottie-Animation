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

## 2026-12-18 - v2 proportions sample (pending review)
- After a reference image was shared, tried a bolder body and longer limbs:
  limbs 8 units (was 6), legs +70 units, arms x1.55, shade offset 15.
- Kept our differentiators: body-colour limbs, capsule eyes, no outlines,
  no boots or dark shared limb colour.

## 2026-12-18 - v3 sample: dark limbs, sneakers, bigger eyes (pending review)
- Requested: limbs as a darker tone of each body colour (body mixed 42%
  toward Deep), straight legs, cream sneakers with a sole in the body shade,
  eyes 35% bigger with a double shine, new "amazed" expression.
- Kept apart from the reference: each character's limbs follow its own
  colour (not one shared dark colour), own sneaker shape, our cast, palette
  and eyes. Changing colours alone would not make a copy safe.
- Known trade-off: dark limbs have lower contrast on the navy background.

## 2026-12-18 - v4 sample: pill eyes, blush, noodle arms (pending review)
- Wide pill eyes (17 x 12.5 units at scale 1, shown at 1.15), cheek blush
  (#FF5C8A at 55%), limbs 60% toward Deep, noodle arms with no ball hands,
  torso larger relative to eyes and legs.
- Risk noted: the combination is now close to the LottieFiles mascots.
  Keep our differentiators (per-colour limbs, cream sneakers, navy world,
  top-left eye shine, inner shade style, own palette and cast).

## 2026-12-18 - v5 sample: new shapes, light from the right (pending review)
- Light direction changed to top-right: inner shade on the left, pupil
  shine on the right, ground shadow offset left plus a soft radial-gradient
  cast shadow (static, cheap to render).
- New shapes: six-point star, tall rectangle (plus square, circle).
- Vivid palette direction with our own hex values: Flamingo #FF5FA8,
  Tangerine #FF7F2A, Grape #8E5BFF, Aqua Mint #2ED8B6, Lemon #FFCB2E,
  Cobalt #3D7BFF.
- Not done on purpose: a seven-point star and colours sampled from the
  LottieFiles banner. With the other borrowed traits this would recreate
  their mascots, which the brief forbids and which risks a copyright claim.

## 2026-12-18 - v6 sample: stadium eyes, cute smiles, triangle (pending review)
- Eyes: stadium shape (rect with semicircle ends), 36 x 23 units at scale 1.
- Face group (eyes, brows, blush, mouth) scaled to 84% so torsos read bigger.
- Mouths: closed smile with tiny upturned corners; open mouths show a thin
  top-teeth strip (22% of mouth height) and a small tongue. Teeth only
  appear when the mouth is open.
- Slight static body gradient: 16% lighter on the lit (top-right) side.
- Lids scaled to 45% so stadium eyes do not look sleepy.

## 2026-12-18 - v7 sample: open grins, side shading, bigger circle/triangle
- Body gradient changed: horizontal, base colour on the lit right side,
  smoothly darkening (22% toward Deep) to the left. No brightening.
- Mouth set "grin": wide, slightly crooked open grin with a top-teeth band
  and tongue; "gasp" for amazed. Our own drawing of a common cartoon mouth,
  not traced from the reference.
- New larger-torso shapes: circleBig (r 80), triangleBig.

## 2026-12-18 - v8 sample: reference-style mouths, full-height pupils
- Smile ("dSmile"): wide mouth, gently curved top edge, deep round bottom,
  pink tongue, no teeth. Amazed ("teethGasp"): wide rounded open mouth with
  a thin band of top teeth. Simple geometric mouth shapes, redrawn by us.
- Pupils: diameter equals eye height, centred vertically, clipped to the eye.

## 2026-12-18 - v9: no teeth
- Teeth removed after review. Amazed/shocked use a plain rounded open
  mouth with a tongue. Smiles unchanged from v8.

## 2026-12-18 - v10: curvier smiles
- Smile corners lifted (32% of mouth height) and the top edge sags into a
  smile curve, matching the reference screenshot more closely.

## 2026-12-18 - v11: band smiles on the v8 base
- User preferred v8 over v9/v10. Smile is now one thick curved band of
  even width with semicircle ends (stroked arc, round caps), pink tongue
  inside. Amazed mouth back to the v8 version with the thin teeth band.

## 2026-12-18 - v12: curvier band smiles, no tongue
- Smile band deeper (sag 11 units), even width, round ends, no tongue.
- Direction note: user likes an Adventure Time-like simplicity. Borrow the
  feel only (simple line faces, noodle limbs); never its characters.

## 2026-12-18 - v13: back to v9, eyes slightly smaller
- v10 to v12 smiles rejected (looked unsettling). Chosen base: v9 mouths
  (wide smile with tongue, plain open gasp, no teeth). Eyes reduced about
  11% (eyeBoost 1.02 instead of 1.15).

## 2026-12-18 - v14: accessories test (v13 base)
- Short socks (band above the shoe) and mitten gloves in the same colour.
- Hats: beanie with pom-pom, striped beanie, baseball cap. Each shape has a
  hat anchor (x, bottom y, half width) so hats fit any shape.

## 2026-12-18 - v15: white gloves and socks, woolly hats
- Gloves: white cartoon glove (rounded palm, thumb, finger lines) with a
  cuff in the character colour. Socks: white with a character-colour band.
- Hats: woolly beanies with ribbed cuffs; the square gets a smaller tilted
  beanie; the rectangle gets a woolly bobble hat instead of a cap.

## 2026-12-18 - v16: ankle socks, yellow blob
- Socks shortened to an ankle cuff, slimmer than the shoe, so they read as
  separate from it. Added a sixth character: a larger yellow blob (Lemon).

## 2026-12-18 - v17: yellow diamond
- The sixth character is a rounded diamond (Lemon) instead of a blob.

## 2026-12-18 - v18: bigger diamond
- Diamond torso taller and wider (214 x 184 units); face moved up to y 84.

## 2026-12-18 - v19: yellow kite
- Sixth character is an upside-down kite: long upper triangle, short lower
  triangle (side corners at y 140 of 214). Face in the upper part.

## 2026-12-18 - v20: softer, slimmer kite
- Kite toned down toward a diamond (side corners at y 124 instead of 140)
  and slimmer (160 units wide instead of 184).

## 2026-12-18 - v21: pointed woolly hat for the triangle
- New hat type "pointy": tall knitted hat with a floppy tip, stripes,
  ribbed cuff and pom-pom. Fully covers pointed heads (triangle apex).

## 2026-12-18 - v22: smaller pointed hat
- Triangle hat at 78% size, height 66, sitting 16 units higher.

## 2026-12-18 - LOCKED: final cast
- Cast locked with names: Zip (star), Bo (square), Reggie (rectangle),
  Ollie (circle), Kiki (kite, girl), Tess (triangle, girl).
- Girls are shown with two lashes per eye and a bow; body rules unchanged.
- Angry now uses a frown (the old gritted-teeth mouth had teeth).
- Values frozen in docs/previews/phase1/src/cast.mjs.
- Fonts still to confirm (recommendation: Fredoka + Inter).

## 2026-12-18 - Zip is a girl
- Cast is now three girls (Zip, Kiki, Tess) and three boys (Bo, Reggie,
  Ollie). Zip gets lashes and a bow on her beanie.

## 2026-12-18 - Zip renamed Stella
- Star renamed Stella (Latin for star); bow changed to Lemon for contrast
  against her pink body.

## 2026-12-18 - Fonts locked: Fredoka + Inter
- User liked the type on the final sheets (Fredoka 600 titles, Inter
  labels). Phase 1 complete.
