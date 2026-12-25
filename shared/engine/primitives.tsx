// Rough-cut drawing primitives: background, black hole, ship, icons.
// All flat shapes, no blur (style guide section 3), cheap to render.
import React from 'react';
import { C } from '../brand/palette';

export const W = 1920;
export const H = 1080;

const rnd = (i: number, k = 1) => {
  const v = Math.sin(i * 127.1 + k * 311.7) * 43758.5453;
  return v - Math.floor(v);
};

/** Navy world: slow-drifting grid, particles, 2 parallax wave layers. Optional stars. */
export const Background: React.FC<{ t: number; stars?: boolean; lens?: number; lensX?: number; lensY?: number; grid?: boolean; waves?: boolean }> = ({
  t, stars, lens = 0, lensX = W / 2, lensY = H / 2, grid = true, waves = true,
}) => {
  const off = (t * 6) % 48;
  const starList = stars
    ? Array.from({ length: 160 }, (_, i) => {
        const depth = 0.3 + rnd(i, 11) * 0.7; // near stars drift faster (parallax)
        let x = (((rnd(i, 1) * W - t * 9 * depth) % W) + W) % W;
        let y = rnd(i, 2) * H + Math.sin(t * 0.3 + i) * 3 * depth;
        let len = 0;
        if (lens > 0) {
          // push stars away from the lens centre and stretch them into arcs
          const dx = x - lensX;
          const dy = y - lensY;
          const d = Math.max(1, Math.hypot(dx, dy));
          const push = (lens * 220 * 220) / (d + 60);
          x += (dx / d) * push * 0.4;
          y += (dy / d) * push * 0.4;
          len = Math.min(40, push * 0.15);
        }
        const r = 1 + rnd(i, 3) * 2;
        const ang = (Math.atan2(y - lensY, x - lensX) * 180) / Math.PI + 90;
        const tw = 0.55 + 0.45 * Math.sin(t * (1.2 + rnd(i, 12) * 2.5) + i * 1.7);
        return { x, y, r: r * (0.8 + 0.3 * tw), len, ang, o: (0.3 + rnd(i, 4) * 0.6) * tw };
      })
    : [];
  return (
    <svg width={W} height={H} style={{ position: 'absolute', left: 0, top: 0 }}>
      <rect width={W} height={H} fill={C.navy} />
      {/* slow flat 'nebula' glows drifting across the sky */}
      {[0, 1, 2, 3].map((i) => (
        <circle key={'n' + i} cx={(rnd(i, 21) * W + Math.sin(t * 0.07 + i) * 160)} cy={rnd(i, 22) * H * 0.8 + Math.cos(t * 0.05 + i * 2) * 90}
          r={260 + rnd(i, 23) * 220 + Math.sin(t * 0.4 + i) * 20} fill={[C.grape, C.cobalt, C.flamingo, C.aqua][i]} opacity={stars ? 0.045 : 0.03} />
      ))}
      {grid && (
        <g stroke={C.grid} strokeWidth={2} opacity={stars ? 0.5 : 1}>
          {Array.from({ length: 42 }, (_, i) => (
            <line key={'v' + i} x1={i * 48 - off} y1={0} x2={i * 48 - off} y2={H} />
          ))}
          {Array.from({ length: 24 }, (_, i) => (
            <line key={'h' + i} x1={0} y1={i * 48 - off * 0.5} x2={W} y2={i * 48 - off * 0.5} />
          ))}
        </g>
      )}
      {starList.map((s, i) =>
        s.len > 1 ? (
          <rect key={i} x={s.x - s.r / 2} y={s.y - s.len / 2} width={s.r} height={s.len} rx={s.r / 2} fill={C.paper} opacity={s.o}
            transform={`rotate(${s.ang} ${s.x} ${s.y})`} />
        ) : (
          <circle key={i} cx={s.x} cy={s.y} r={s.r} fill={C.paper} opacity={s.o} />
        ),
      )}
      {Array.from({ length: 24 }, (_, i) => (
        <circle key={'p' + i} cx={(rnd(i, 5) * W + t * (8 + rnd(i, 6) * 10)) % W}
          cy={(rnd(i, 7) * H - t * (4 + rnd(i, 8) * 6) + H * 10) % H} r={2 + rnd(i, 9) * 3}
          fill={C.paper} opacity={0.12 + rnd(i, 10) * 0.25} />
      ))}
      {stars && shooting(t)}
      {/* far hills; with a real ground (ground.tsx) they sit behind it and only one layer is left */}
      {waves ? <path d={wave(H - 120, 40, t * 20, 0.004)} fill={C.grid} opacity={0.55} /> : <path d={wave(H - 200, 26, t * 12, 0.004)} fill={C.grid} opacity={0.5} />}
      {waves && <path d={wave(H - 70, 30, -t * 35, 0.006)} fill={C.deep} opacity={0.55} />}
    </svg>
  );
};

/** A shooting star every ~6 s, each on its own path. */
const shooting = (t: number) => {
  const period = 6.3;
  const n = Math.floor(t / period);
  const u = (t - n * period) / 1.1; // visible for 1.1 s
  if (u > 1) return null;
  const x0 = 200 + rnd(n, 31) * 1300;
  const y0 = 60 + rnd(n, 32) * 380;
  const x = x0 + u * 520;
  const y = y0 + u * 200;
  const o = Math.sin(Math.PI * u);
  return (
    <g opacity={o}>
      <line x1={x - 140} y1={y - 54} x2={x} y2={y} stroke={C.paper} strokeWidth={3} strokeLinecap="round" opacity={0.5} />
      <circle cx={x} cy={y} r={4} fill={C.paper} />
    </g>
  );
};

const wave = (y0: number, amp: number, shift: number, k: number) => {
  let d = `M0,${H} L0,${y0}`;
  for (let x = 0; x <= W; x += 40) d += ` L${x},${(y0 + Math.sin((x + shift) * k) * amp).toFixed(1)}`;
  return d + ` L${W},${H} Z`;
};

/** Flat black hole: disc, photon ring, accretion bands (back and front), lensing arcs. */
export const BlackHole: React.FC<{ r: number; t: number; lens?: boolean | number; spin?: number }> = ({ r, t, lens = true, spin = 1 }) => {
  // lens can fade (0..1) so a black hole can gain or lose its glowing ring smoothly
  const lk = lens === true ? 1 : lens === false ? 0 : lens;
  const bands = [
    { k: 2.3, c: C.tangerine, o: 0.35 },
    { k: 1.95, c: C.lemon, o: 0.55 },
    { k: 1.6, c: C.paper, o: 0.9 },
  ];
  const ry = 0.26;
  const rot = t * 30 * spin;
  const stripes = (rr: number, front: boolean) =>
    Array.from({ length: 10 }, (_, i) => {
      const a = ((i * 36 + rot) % 360) * (Math.PI / 180);
      const y = Math.sin(a) * rr * ry;
      if (front ? y < 0 : y >= 0) return null;
      return <circle key={i} cx={Math.cos(a) * rr} cy={y} r={r * 0.05} fill={C.deep} opacity={0.25} />;
    });
  // gas spiralling in: each blob circles faster and fades as it nears the edge
  const gas = (front: boolean) =>
    Array.from({ length: 14 }, (_, i) => {
      const life = (t * 0.22 + i / 14) % 1;
      const rr = r * (2.4 - 1.35 * life);
      const a = (i * 2.4 + life * 9 * spin) % (Math.PI * 2);
      const y = Math.sin(a) * rr * ry;
      if (front ? y < 0 : y >= 0) return null;
      return <circle key={'g' + i} cx={Math.cos(a) * rr} cy={y} r={Math.max(1.5, r * 0.045 * (1 - life * 0.6))}
        fill={i % 3 ? C.lemon : C.tangerine} opacity={Math.sin(Math.PI * life) * 0.85} />;
    });
  return (
    <svg style={{ position: 'absolute', overflow: 'visible', left: 0, top: 0 }} width={1} height={1}>
      {/* back half of the disc */}
      {bands.map((b, i) => (
        <path key={'b' + i} d={`M${-r * b.k},0 A${r * b.k},${r * b.k * ry} 0 0 1 ${r * b.k},0 L${r * (b.k - 0.3)},0 A${r * (b.k - 0.3)},${r * (b.k - 0.3) * ry} 0 0 0 ${-r * (b.k - 0.3)},0 Z`}
          fill={b.c} opacity={b.o * 0.7} />
      ))}
      {stripes(r * 1.9, false)}
      {lk > 0 && (
        <>
          <ellipse cx={0} cy={0} rx={r * (1.28 + 0.02 * Math.sin(t * 1.7))} ry={r * (1.22 + 0.02 * Math.sin(t * 1.7))} fill="none" stroke={C.lemon} strokeWidth={r * 0.16} opacity={(0.55 + 0.15 * Math.sin(t * 1.3)) * lk} />
          <ellipse cx={0} cy={0} rx={r * 1.12} ry={r * 1.1} fill="none" stroke={C.paper} strokeWidth={r * 0.06} opacity={0.9 * lk} />
        </>
      )}
      {gas(false)}
      <circle r={r} fill={C.deep} />
      <circle r={r * 1.02} fill="none" stroke={C.paper} strokeWidth={Math.max(2, r * 0.03) * (1 + 0.35 * Math.sin(t * 3))} opacity={0.7 + 0.25 * Math.sin(t * 2.3)} />
      {gas(true)}
      {/* front half of the disc, over the hole */}
      {bands.map((b, i) => (
        <path key={'f' + i} d={`M${-r * b.k},0 A${r * b.k},${r * b.k * ry} 0 0 0 ${r * b.k},0 L${r * (b.k - 0.3)},0 A${r * (b.k - 0.3)},${r * (b.k - 0.3) * ry} 0 0 1 ${-r * (b.k - 0.3)},0 Z`}
          fill={b.c} opacity={b.o} />
      ))}
      {stripes(r * 1.9, true)}
    </svg>
  );
};

/** Simple flat icons drawn around (0,0), roughly s px wide. */
export const Icon: React.FC<{ k: string; s: number; t: number; color?: string }> = ({ k, s, t, color }) => {
  const u = s / 100;
  const c = color ?? C.paper;
  const g = (children: React.ReactNode) => (
    <svg style={{ position: 'absolute', overflow: 'visible', left: 0, top: 0 }} width={1} height={1}>
      <g transform={`scale(${u})`}>{children}</g>
    </svg>
  );
  switch (k) {
    case 'rocket':
      return g(<>
        <path d="M0,-50 C22,-30 22,10 14,30 L-14,30 C-22,10 -22,-30 0,-50Z" fill={C.paper} />
        <circle cy={-10} r={9} fill={C.cobalt} />
        <path d="M-14,10 L-28,36 L-12,30Z M14,10 L28,36 L12,30Z" fill={C.flamingo} />
        <path d={`M-8,32 L0,${50 + Math.sin(t * 20) * 6} L8,32Z`} fill={C.tangerine} />
      </>);
    case 'radio':
      return g(<>
        <rect x={-6} y={-10} width={12} height={50} fill={C.paper} />
        {[20, 34, 48].map((r, i) => (
          <path key={i} d={`M${-r},${-10 - r * 0.2} A${r},${r} 0 0 1 ${r},${-10 - r * 0.2}`} fill="none" stroke={C.aqua} strokeWidth={6} strokeLinecap="round" />
        ))}
      </>);
    case 'light':
      return g(<path d="M-50,0 L-30,-14 L-10,14 L10,-14 L30,14 L50,0" fill="none" stroke={C.lemon} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" />);
    case 'hole':
      return g(<><ellipse rx={46} ry={16} fill={C.deep} /><ellipse cy={-4} rx={46} ry={12} fill="none" stroke={C.paper} strokeWidth={4} opacity={0.5} /></>);
    case 'tunnel':
      return g(<><path d="M-46,30 L-46,-6 A46,46 0 0 1 46,-6 L46,30Z" fill={C.grape} /><path d="M-26,30 L-26,0 A26,26 0 0 1 26,0 L26,30Z" fill={C.deep} /></>);
    case 'vacuum':
      return g(<><rect x={-30} y={-6} width={44} height={34} rx={10} fill={C.tangerine} /><path d="M14,4 Q40,-20 34,-46" fill="none" stroke={C.paper} strokeWidth={6} /><circle cx={-18} cy={30} r={7} fill={C.ink} /><circle cx={4} cy={30} r={7} fill={C.ink} /></>);
    case 'cross':
      return g(<path d="M-46,-46 L46,46 M46,-46 L-46,46" stroke={C.red} strokeWidth={12} strokeLinecap="round" />);
    case 'notebook':
      return g(<><rect x={-36} y={-46} width={72} height={92} rx={6} fill={C.paper} />{[-24, -8, 8, 24].map((y) => <path key={y} d={`M-24,${y} L24,${y}`} stroke={C.cobalt} strokeWidth={3} />)}<path d="M-20,-30 Q-6,-40 6,-30 T26,-30" fill="none" stroke={C.ink} strokeWidth={3} /></>);
    case 'book':
      return g(<><rect x={-40} y={-50} width={80} height={100} rx={6} fill={C.flamingo} /><rect x={-30} y={-40} width={60} height={22} rx={3} fill={C.paper} /></>);
    case 'calendar':
      return g(<><rect x={-44} y={-40} width={88} height={84} rx={8} fill={C.paper} /><rect x={-44} y={-40} width={88} height={22} rx={8} fill={C.flamingo} /></>);
    case 'server':
      return g(<>{[0, 1, 2, 3].map((i) => (<g key={i}><rect x={-60} y={-60 + i * 30} width={120} height={26} rx={4} fill={C.grid} />{[0, 1, 2].map((j) => <circle key={j} cx={30 + j * 10} cy={-47 + i * 30} r={3} fill={Math.floor(t * 4 + i + j) % 2 ? C.aqua : C.lemon} />)}</g>))}</>);
    case 'laptop':
      return g(<><rect x={-40} y={-34} width={80} height={52} rx={4} fill={C.paper} /><rect x={-34} y={-28} width={68} height={40} fill={C.cobalt} /><path d="M-52,22 L52,22 L44,30 L-44,30Z" fill={C.paper} /></>);
    case 'telescope': { // a small telescope on a tripod that slowly follows the sky
      const a = -24 + 4 * Math.sin(t * 0.6);
      return g(<>
        <path d="M0,8 L-26,52 M0,8 L26,52 M0,8 L2,50" stroke="#8A8FA8" strokeWidth={5} strokeLinecap="round" />
        <g transform={`rotate(${a})`}>
          <path d="M-40,-32 L-14,-32" stroke="#C9CCDA" strokeWidth={5} strokeLinecap="round" />
          <path d="M-32,-24 L-32,-16 M-20,-24 L-20,-16" stroke="#8A8FA8" strokeWidth={3} transform="translate(0,-6)" />
          <rect x={-60} y={-7} width={16} height={14} rx={3} fill="#8A8FA8" />
          <rect x={-46} y={-14} width={84} height={28} rx={5} fill={C.paper} />
          <rect x={-46} y={2} width={84} height={12} rx={5} fill="#C9CCDA" />
          <rect x={-28} y={-15} width={7} height={30} rx={2} fill="#F28C38" />
          <rect x={8} y={-15} width={7} height={30} rx={2} fill="#F28C38" />
          <rect x={34} y={-19} width={20} height={38} rx={5} fill={C.paper} />
          <rect x={34} y={2} width={20} height={17} rx={5} fill="#C9CCDA" />
          <ellipse cx={54} cy={0} rx={5} ry={17} fill={C.cobalt} />
          <ellipse cx={55} cy={-5} rx={2} ry={7} fill={C.paper} opacity={0.6 + 0.3 * Math.sin(t * 2)} />
        </g>
        <circle cy={8} r={7} fill="#6B7090" />
      </>);
    }
    case 'puzzleA':
      return g(<path d="M-50,-40 L10,-40 L10,-14 A12,12 0 1 1 10,10 L10,40 L-50,40Z" fill={C.cobalt} />);
    case 'puzzleB':
      return g(<path d="M50,-40 L-10,-40 L-10,-14 A12,12 0 1 0 -10,10 L-10,40 L50,40Z" fill={C.flamingo} />);
    case 'rock':
      return g(<path d="M-40,-10 L-20,-36 L20,-34 L42,-6 L30,30 L-24,34Z" fill="#8A8FA8" />);
    case 'earth':
      return g(<><circle r={46} fill={C.cobalt} /><path d="M-30,-20 Q-10,-34 6,-20 Q0,0 -24,4Z M10,10 Q30,6 34,22 Q20,36 6,26Z" fill={C.aqua} /></>);
    case 'moon':
      return g(<circle r={30} fill="#C9CCDA" />);
    case 'drain':
      return g(<>{[40, 28, 16].map((r, i) => <path key={i} d={`M${r},0 A${r},${r * 0.5} 0 1 1 ${-r * 0.8},${r * 0.3}`} fill="none" stroke={C.aqua} strokeWidth={5} transform={`rotate(${t * 120 + i * 40})`} />)}<circle r={6} fill={C.deep} /></>);
    case 'spaghetti':
      return g(<><ellipse cy={14} rx={50} ry={16} fill={C.paper} />{[-20, -6, 8, 22].map((x, i) => <path key={i} d={`M${x},10 q8,-20 -4,-34 q-10,-14 6,-24`} fill="none" stroke={C.lemon} strokeWidth={5} />)}<circle cx={-8} cy={-4} r={9} fill={C.red} /></>);
    case 'marble':
      return g(<><circle r={20} fill={C.cobalt} /><path d="M-12,-6 Q0,-16 10,-4" stroke={C.aqua} strokeWidth={5} fill="none" /></>);
    case 'flame':
      return g(<path d={`M0,${-40 - Math.sin(t * 9) * 6} C20,-20 26,0 18,20 C10,36 -10,36 -18,20 C-26,0 -20,-20 0,${-40 - Math.sin(t * 9) * 6}Z`} fill={C.tangerine} />);
    case 'thruster':
      return g(<>{[0, 1, 2].map((i) => <circle key={i} cx={0} cy={20 + ((t * 80 + i * 20) % 60)} r={10 - i * 2} fill={C.paper} opacity={0.7 - i * 0.2} />)}</>);
    case 'heart':
      return g(<path d={`M-60,0 L-30,0 L-20,-${20 + 10 * Math.abs(Math.sin(t * 6))} L-8,24 L4,-10 L12,0 L60,0`} fill="none" stroke={C.flamingo} strokeWidth={6} strokeLinejoin="round" />);
    default:
      return g(<circle r={30} fill={c} />);
  }
};
