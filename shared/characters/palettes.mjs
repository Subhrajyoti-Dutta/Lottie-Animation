// Phase 1 palette proposals for "Behind the Questions".
// Design-only data used by the static preview renderer. The chosen palette
// will later move to shared/brand/palette.ts (Phase 2).

/** Mix two hex colours. t = 0 returns a, t = 1 returns b. */
export function mix(a, b, t) {
  const pa = hexToRgb(a);
  const pb = hexToRgb(b);
  const c = pa.map((v, i) => Math.round(v + (pb[i] - v) * t));
  return '#' + c.map((v) => v.toString(16).padStart(2, '0')).join('').toUpperCase();
}

export function hexToRgb(hex) {
  const h = hex.replace('#', '');
  return [0, 2, 4].map((i) => parseInt(h.slice(i, i + 2), 16));
}

/** WCAG relative luminance and contrast ratio. */
function lum(hex) {
  return hexToRgb(hex)
    .map((v) => v / 255)
    .map((v) => (v <= 0.03928 ? v / 12.92 : ((v + 0.055) / 1.055) ** 2.4))
    .reduce((acc, v, i) => acc + v * [0.2126, 0.7152, 0.0722][i], 0);
}
export function contrast(a, b) {
  const [x, y] = [lum(a), lum(b)].sort((m, n) => n - m);
  return (x + 0.05) / (y + 0.05);
}

/** Shade rule: inner shade = body colour mixed 30% toward the deep navy. */
export const shadeOf = (hex, p) => mix(hex, p.deep, 0.3);

export const palettes = [
  {
    id: 'A',
    name: 'Candy Pop',
    mood: 'Brightest and most playful. Strong contrast, very "YouTube".',
    navy: '#0F1630', // background base
    deep: '#070B1C', // ground shadows, shade mixing
    ink: '#121831', // pupils, mouths, brows
    paper: '#F6F2E9', // main text, eye whites
    grid: '#1C2547',
    colours: [
      { name: 'Sun', hex: '#FFC83D' },
      { name: 'Coral', hex: '#FF6B5E' },
      { name: 'Teal', hex: '#22C7B5' },
      { name: 'Sky', hex: '#4FA3F7' },
      { name: 'Lilac', hex: '#B08CFF' },
      { name: 'Mint', hex: '#8BE58F' },
    ],
  },
  {
    id: 'B',
    name: 'Night Arcade',
    mood: 'Warmer and punchier, with hot pink and orange. More dramatic.',
    navy: '#121638',
    deep: '#080A20',
    ink: '#13163A',
    paper: '#FFF4EC',
    grid: '#1F2552',
    colours: [
      { name: 'Tangerine', hex: '#FF8A2B' },
      { name: 'Hot Pink', hex: '#FF4F8B' },
      { name: 'Gold', hex: '#FFD53D' },
      { name: 'Aqua', hex: '#2FE0D2' },
      { name: 'Violet', hex: '#9D7BFF' },
      { name: 'Lime', hex: '#C3F25A' },
    ],
  },
  {
    id: 'C',
    name: 'Print Shop',
    mood: 'Softer, slightly muted "risograph" feel. Calmer and more grown-up.',
    navy: '#14213D',
    deep: '#0A1226',
    ink: '#16213B',
    paper: '#F3EAD7',
    grid: '#1F2E50',
    colours: [
      { name: 'Mustard', hex: '#F2B544' },
      { name: 'Tomato', hex: '#EE5A3F' },
      { name: 'Sage', hex: '#8DCBA0' },
      { name: 'Powder', hex: '#7DB8EA' },
      { name: 'Rose', hex: '#F49AB4' },
      { name: 'Sand', hex: '#E7D3A8' },
    ],
  },
];
