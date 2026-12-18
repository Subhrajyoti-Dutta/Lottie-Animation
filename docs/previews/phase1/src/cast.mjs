// FINAL (locked 2026-12-18): the "Behind the Questions" cast.
// One place that defines the look. Phase 2 ports these values to
// shared/brand/palette.ts and shared/characters/ as typed Remotion props.
import { character } from './character.mjs';
import { palettes, shadeOf } from './palettes.mjs';

/** Final channel palette: navy world from palette A + our own vivid colours. */
export const palette = {
  ...palettes[0],
  colours: [
    { name: 'Flamingo', hex: '#FF5FA8' },
    { name: 'Tangerine', hex: '#FF7F2A' },
    { name: 'Grape', hex: '#8E5BFF' },
    { name: 'Aqua Mint', hex: '#2ED8B6' },
    { name: 'Lemon', hex: '#FFCB2E' },
    { name: 'Cobalt', hex: '#3D7BFF' },
  ],
};
const p = palette;
const C = (name) => p.colours.find((c) => c.name === name).hex;

/** Shared style rules, identical for every character. */
export function baseStyle(colour) {
  return {
    colour,
    shadeColour: shadeOf(colour, p),
    palette: p,
    // body
    bodyGradient: true, // smooth darkening away from the light
    light: 'right', // light from the top-right, shade on the left
    shadeOff: 14,
    softShadow: true,
    // face
    eyes: 'pill', // stadium eyes
    fullPupil: true, // pupil as tall as the eye
    doubleShine: true,
    eyeBoost: 1.02,
    eyeGap: 1.0,
    lidScale: 0.45,
    faceScale: 0.84,
    blush: '#FF5C8A',
    cute: true,
    mouthSet: 'ref', // wide smile with tongue, plain open gasp, no teeth
    // limbs
    limbs: 'dark',
    darkMix: 0.6,
    limbW: 8,
    legExtra: 48,
    armScale: 1.45,
    noodle: true,
    straightLegs: true,
    // outfit: white socks and gloves with a band in the body colour
    shoes: { upper: p.paper, sole: shadeOf(colour, p) },
    socks: { main: p.paper, band: colour },
    gloves: { hand: p.paper, cuff: colour },
  };
}

/** The six characters. Names are working names. */
export const CAST = [
  {
    id: 'stella', name: 'Stella', shape: 'star6', colour: C('Flamingo'), girl: true,
    hat: { type: 'beanie', ribs: true, colour: C('Aqua Mint'), accent: p.paper },
    bow: { x: 125, y: 58, colour: C('Lemon'), size: 15, tilt: 15 },
  },
  {
    id: 'bo', name: 'Bo', shape: 'squareBold', colour: C('Grape'), girl: false,
    hat: { type: 'stripes', ribs: true, colour: C('Lemon'), accent: C('Tangerine'), scale: 0.62, dx: -18, dy: 4, tilt: -12 },
  },
  {
    id: 'reggie', name: 'Reggie', shape: 'rect', colour: C('Aqua Mint'), girl: false,
    hat: { type: 'stripes', ribs: true, colour: C('Flamingo'), accent: p.paper, scale: 0.96 },
  },
  { id: 'ollie', name: 'Ollie', shape: 'circleBig', colour: C('Cobalt'), girl: false },
  {
    id: 'kiki', name: 'Kiki', shape: 'diamond', colour: C('Lemon'), girl: true,
    bow: { x: 76, y: 34, colour: C('Flamingo'), size: 18, tilt: -20 },
  },
  {
    id: 'tess', name: 'Tess', shape: 'triangleBig', colour: C('Tangerine'), girl: true,
    hat: { type: 'pointy', colour: C('Grape'), accent: p.paper, accent2: C('Lemon'), height: 66, scale: 0.78, dy: -16 },
    bow: { x: 124, y: 56, colour: C('Flamingo'), size: 15, tilt: 15 },
  },
];

/**
 * Render a cast member. `girl` adds lashes (and the bow defined above).
 * extra: expression, pose, stride, size, or { hat: null } to remove a hat.
 */
export function renderMember(m, extra = {}) {
  return character({
    ...baseStyle(m.colour),
    shape: m.shape,
    ...(m.hat ? { hat: m.hat } : {}),
    ...(m.bow ? { bow: m.bow } : {}),
    lashes: m.girl,
    ...extra,
  });
}
