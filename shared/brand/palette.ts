// Channel palette (locked 2026-12-18). Mirrors docs/style-guide.md.
export const C = {
  navy: '#0F1630',
  grid: '#1C2547',
  deep: '#070B1C',
  ink: '#121831',
  paper: '#F6F2E9',
  flamingo: '#FF5FA8',
  tangerine: '#FF7F2A',
  grape: '#8E5BFF',
  aqua: '#2ED8B6',
  lemon: '#FFCB2E',
  cobalt: '#3D7BFF',
  blush: '#FF5C8A',
  red: '#E8413C',
} as const;

export type ColourName = keyof typeof C;
/** Accepts a palette name or a raw hex value. */
export const col = (c?: string) => (c && c in C ? C[c as ColourName] : c ?? C.paper);
