// Video 007: the full-frame places the story happens in. Drawn in screen coordinates (0..1920 x 0..1080, with 110 px
// spare on every side for the slow camera), placed at x=960, y=540. `items` picks the furniture, so headings always
// get an empty wall. No faces on props, no shadows under the cast; the floor starts at y 880 and the cast stands at 960.
import React from 'react';
import { kf } from '../../shared/engine/kf';
import { C } from '../../shared/brand/palette';
import { S, c01, ez, rnd, mix } from '../../shared/engine/props';
import { registerElement } from '../../shared/engine/registry';
import { P, regPlace, sh, T, has, Glow, Wall, Win, Plant, Shelf } from '../../shared/engine/placekit';

const ST = '#E9DFCF';
/** Sky colours by time of day: 0 night, 0.5 dawn or dusk, 1 full day. */
const skyAt = (d: number) => (d < 0.5 ? [mix('#0E1440', '#4B3A86', d * 2), mix('#273074', '#F08A5C', d * 2)] : [mix('#4B3A86', '#4E9FDC', d * 2 - 1), mix('#F08A5C', '#BFE6F5', d * 2 - 1)]);

/** Ollie's big window: a town under a sky that follows `day`; the Sun and the Moon trade places. */
const Pane: React.FC<{ x: number; y: number; w: number; h: number; d: number; t: number }> = ({ x, y, w, h, d, t }) => {
  const [a, b] = skyAt(d); const id = 'pn7';
  return (
    <g transform={`translate(${x},${y})`}>
      <defs><linearGradient id={id} x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={b} /></linearGradient><clipPath id={id + 'c'}><rect x={-w / 2} y={-h / 2} width={w} height={h} rx={14} /></clipPath></defs>
      <g clipPath={`url(#${id}c)`}>
        <rect x={-w / 2} y={-h / 2} width={w} height={h} fill={`url(#${id})`} />
        {d < 0.6 && Array.from({ length: 26 }, (_, i) => <circle key={i} cx={-w / 2 + w * rnd(i, 3)} cy={-h / 2 + h * 0.6 * rnd(i, 4)} r={1.5 + 2 * rnd(i, 5)} fill={C.paper} opacity={(1 - d / 0.6) * (0.4 + 0.55 * Math.abs(Math.sin(t * 0.9 + i)))} />)}
        <circle cx={w * 0.2} cy={h * 0.62 - h * 0.88 * d} r={h * 0.11} fill={C.lemon} />
        <g transform={`translate(${-w * 0.2},${-h * 0.24 + h * 0.95 * d})`}><circle r={h * 0.1} fill="#F6EFD8" /><circle cx={-h * 0.03} cy={h * 0.02} r={h * 0.022} fill="#DDD3B6" /><circle cx={h * 0.035} cy={-h * 0.03} r={h * 0.015} fill="#DDD3B6" /></g>
        {[0, 1].map((i) => <g key={i} transform={`translate(${-w / 2 + ((t * 8 + i * w * 0.6) % (w * 1.3)) - w * 0.1},${-h * 0.3 + i * h * 0.16})`} opacity={0.25 + 0.6 * d} fill={C.paper}><ellipse rx={w * 0.1} ry={h * 0.035} /><ellipse cx={w * 0.03} cy={-h * 0.03} rx={w * 0.05} ry={h * 0.04} /></g>)}
        {Array.from({ length: 9 }, (_, i) => { const bw = w / 9, bh = h * (0.16 + 0.2 * rnd(i, 8)); return <g key={i} transform={`translate(${-w / 2 + i * bw},${h / 2 - bh})`}><rect width={bw + 1} height={bh} fill={mix('#1B2350', '#6C86B4', d)} />{[0, 1, 2, 3].map((j) => rnd(i * 5 + j, 9) > 0.35 && <rect key={j} x={bw * (j % 2 ? 0.58 : 0.2)} y={bh * 0.16 + Math.floor(j / 2) * 26} width={bw * 0.22} height={14} rx={2} fill={mix(C.lemon, '#CFE3F2', d)} opacity={0.9} />)}</g>; })}
      </g>
      <path d={`M0,${-h / 2} V${h / 2} M${-w / 2},${-h * 0.04} H${w / 2}`} stroke={ST} strokeWidth={10} />
      <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={14} fill="none" stroke={ST} strokeWidth={18} />
      <rect x={-w / 2 - 26} y={h / 2 + 4} width={w + 52} height={20} rx={8} fill={ST} />
    </g>
  );
};

// ------------------------------------------------------------------ Ollie's flat. day 0..1 (sky), breathe 0..1 (the wallpaper swells), lamp 0..1
regPlace('x007_flat', (el, p, t, lt) => {
  const d = c01(kf(el.day, p, 1)), br = c01(kf(el.breathe, p, 0)), lamp = c01(kf(el.lamp, p, 1 - d)); const h = has(el, ['window', 'bed', 'plant']);
  const a = mix('#2A2A66', '#3F78A0', d), b = mix('#43408C', '#6FA9BE', d), fl = mix('#4F3A5E', '#A06F50', d), str = mix('#54509E', '#7FB8C8', d);
  const swell = (i: number, y: number) => br * (34 * Math.sin(t * 1.15 + i * 0.55) * Math.sin(((y + 120) / 1000) * Math.PI) + 12 * Math.sin(t * 0.8 + y * 0.012 + i));
  return P(el, lt, <g>
    <Wall id={`f7w${Math.round(d * 40)}`} a={a} b={b} floor={fl} />
    {Array.from({ length: 19 }, (_, i) => { const x = -110 + i * 120; const pts = Array.from({ length: 13 }, (_, j) => { const y = -120 + j * 82; return [x + swell(i, y), y]; }); return <path key={i} d={'M' + pts.map(([u, v]) => `${(u - 17).toFixed(1)},${v}`).join(' L') + ' L' + pts.slice().reverse().map(([u, v]) => `${(u + 17 + 22 * br * Math.abs(Math.sin(t * 1.15 + i * 0.55))).toFixed(1)},${v}`).join(' L') + 'Z'} fill={str} opacity={0.42} />; })}
    <rect x={-120} y={864} width={2160} height={18} fill={sh(b, 0.35)} />
    {h('window') && <Pane x={el.wx ?? 420} y={el.wy ?? 410} w={el.ww ?? 470} h={el.wh ?? 370} d={d} t={t} />}
    {h('poster') && <g transform="translate(1640,330)"><rect x={-90} y={-115} width={180} height={230} rx={8} fill={ST} /><rect x={-76} y={-101} width={152} height={202} fill={mix('#5B3A8C', '#8B5CF6', d)} /><circle cx={14} cy={-26} r={38} fill={C.lemon} /><path d="M-76,101 V44 Q-30,8 10,46 T76,30 V101Z" fill={C.flamingo} /></g>}
    {h('lamp') && <g>{lamp > 0.02 && <Glow id="f7l" x={1740} y={500} r={340} c={C.lemon} o={0.34 * lamp} />}<rect x={1734} y={520} width={12} height={364} fill="#D9C9A8" /><path d="M1676,540 L1702,440 H1778 L1804,540Z" fill={mix('#D8B25A', C.lemon, lamp)} /><rect x={1692} y={876} width={96} height={14} rx={7} fill="#B9A888" /></g>}
    {h('bed') && <g transform={`translate(${el.bx ?? 1280},0)`}><rect x={-300} y={560} width={36} height={330} rx={14} fill="#9C6B4E" /><rect x={276} y={690} width={30} height={200} rx={12} fill="#9C6B4E" /><rect x={-282} y={790} width={566} height={56} rx={14} fill="#7E5540" /><rect x={-276} y={742} width={556} height={62} rx={22} fill={mix('#D9D3EA', C.paper, d)} /><rect x={-256} y={690} width={160} height={72} rx={32} fill={C.paper} /><path d="M-90,744 Q-60,716 0,722 H262 Q284,722 284,748 V826 H-90Z" fill={C.cobalt} /><path d="M-90,744 Q-60,716 0,722 H40 V826 H-90Z" fill="#8FB4FF" />{[0, 1, 2, 3].map((i) => <circle key={i} cx={90 + i * 50} cy={772 + (i % 2) * 24} r={9} fill={C.lemon} opacity={0.85} />)}</g>}
    {h('desk') && <g transform={`translate(${el.dx ?? 1380},0)`}><rect x={-260} y={722} width={520} height={28} rx={8} fill="#C98B5C" /><rect x={-236} y={750} width={26} height={140} fill="#9C6B4E" /><rect x={210} y={750} width={26} height={140} fill="#9C6B4E" /><rect x={-190} y={690} width={64} height={32} rx={5} fill={C.flamingo} /><rect x={-184} y={666} width={56} height={24} rx={5} fill={C.aqua} /></g>}
    {h('kitchen') && <g><rect x={1180} y={690} width={640} height={26} rx={6} fill={ST} /><rect x={1200} y={716} width={600} height={174} fill={mix('#4B5FA8', '#5FB0A8', d)} />{[0, 1, 2, 3].map((i) => <g key={i}><rect x={1212 + i * 148} y={730} width={134} height={146} rx={8} fill={mix('#5B70BE', '#7CC6BC', d)} /><rect x={1262 + i * 148} y={744} width={34} height={8} rx={4} fill={ST} /></g>)}
      <rect x={1600} y={320} width={220} height={150} rx={10} fill={mix('#4B5FA8', '#5FB0A8', d)} /><rect x={1612} y={332} width={92} height={126} rx={6} fill={mix('#5B70BE', '#7CC6BC', d)} /><rect x={1716} y={332} width={92} height={126} rx={6} fill={mix('#5B70BE', '#7CC6BC', d)} />
      <g transform="translate(1690,690)"><rect x={-34} y={-64} width={68} height={64} rx={12} fill={C.tangerine} /><path d="M34,-48 q30,2 0,34" fill="none" stroke={C.tangerine} strokeWidth={10} />{[0, 1].map((i) => <path key={i} d={`M${-10 + i * 20},-76 q10,-14 0,-26 q-10,-14 0,-26`} fill="none" stroke={C.paper} strokeWidth={5} strokeLinecap="round" opacity={0.3 + 0.3 * Math.sin(t * 2 + i * 2)} />)}</g></g>}
    {h('rug') && <ellipse cx={960} cy={970} rx={560} ry={50} fill={mix('#6D3F86', '#E88AA8', d)} opacity={0.65} />}
    {h('plant') && <Plant x={el.px ?? 120} y={886} t={t} />}
  </g>);
});

// ------------------------------------------------------------------ Randy's room in San Diego, winter 1963. day 0..1
regPlace('x007_boyroom', (el, p, t, lt) => {
  const d = c01(kf(el.day, p, 0.8)); const h = has(el, ['window', 'pennant', 'radio']);
  const wood = mix('#4A3042', '#B5764C', d);
  return P(el, lt, <g>
    <Wall id={`b7w${Math.round(d * 40)}`} a={mix('#26436A', '#4FA39A', d)} b={mix('#335C7E', '#7CC4B0', d)} floor={mix('#463048', '#94603F', d)} />
    <rect x={-120} y={640} width={2160} height={224} fill={wood} />{Array.from({ length: 19 }, (_, i) => <line key={i} x1={-100 + i * 118} x2={-100 + i * 118} y1={644} y2={862} stroke={sh(wood, 0.25)} strokeWidth={5} />)}<rect x={-120} y={630} width={2160} height={18} fill={mix('#6A4658', '#D39A68', d)} />
    {h('window') && <g><Win x={el.wx ?? 330} y={390} w={330} h={280} n={1 - d} t={t} frame="#F3E6CC" />{[0, 1].map((s) => <path key={s} d={`M${(el.wx ?? 330) + (s ? 1 : -1) * 205},236 Q${(el.wx ?? 330) + (s ? 1 : -1) * (150 + 5 * Math.sin(t))},400 ${(el.wx ?? 330) + (s ? 1 : -1) * 190},560 L${(el.wx ?? 330) + (s ? 1 : -1) * 250},560 L${(el.wx ?? 330) + (s ? 1 : -1) * 244},236Z`} fill={C.tangerine} />)}<rect x={(el.wx ?? 330) - 262} y={222} width={524} height={14} rx={7} fill="#7A4B34" /></g>}
    {h('pennant') && <g transform="translate(1610,330)"><path d={`M-130,-52 L150,${4 * Math.sin(t * 1.4)} L-130,52Z`} fill={C.cobalt} /><rect x={-140} y={-56} width={18} height={112} fill={C.lemon} /><T x={-32} y={12} s={34}>San Diego</T></g>}
    {h('shelf') && <Shelf x={1650} y={500} w={300} h={560} rows={4} wood="#8A5A3C" />}
    {h('radio') && <g transform={`translate(${el.rx ?? 1640},0)`}><rect x={-190} y={738} width={380} height={24} rx={6} fill={mix('#6A4658', '#D39A68', d)} /><rect x={-168} y={762} width={22} height={128} fill={sh(wood, 0.2)} /><rect x={146} y={762} width={22} height={128} fill={sh(wood, 0.2)} />
      <rect x={-120} y={628} width={190} height={110} rx={20} fill="#C7503A" /><circle cx={-68} cy={684} r={38} fill="#F3E6CC" />{[0, 1, 2, 3].map((i) => <line key={i} x1={-94} x2={-42} y1={666 + i * 12} y2={666 + i * 12} stroke="#C7503A" strokeWidth={4} />)}<circle cx={28} cy={664} r={16} fill={C.lemon} /><line x1={28} y1={664} x2={28 + 12 * Math.cos(t * 0.4)} y2={664 + 12 * Math.sin(t * 0.4)} stroke="#7A2F22" strokeWidth={4} /><rect x={4} y={694} width={48} height={12} rx={6} fill="#F3E6CC" />
      {[0, 1, 2].map((i) => { const u = (t * 0.35 + i / 3) % 1; return <g key={i} transform={`translate(${-20 + 40 * Math.sin(u * 5 + i)},${610 - 150 * u})`} opacity={Math.sin(u * Math.PI)}><ellipse cx={0} cy={0} rx={11} ry={8} fill={C.lemon} transform="rotate(-20)" /><path d="M9,-3 V-38 Q22,-32 24,-18" fill="none" stroke={C.lemon} strokeWidth={5} /></g>; })}</g>}
    {h('bed') && <g transform={`translate(${el.bx ?? 1240},0)`}><rect x={-310} y={600} width={30} height={290} rx={8} fill="#6B4130" /><rect x={290} y={690} width={26} height={200} rx={8} fill="#6B4130" /><rect x={-290} y={786} width={590} height={50} rx={10} fill="#7A4B34" /><rect x={-284} y={738} width={576} height={60} rx={20} fill="#F3E6CC" /><rect x={-262} y={686} width={160} height={72} rx={32} fill={C.paper} /></g>}
  </g>);
});

// ------------------------------------------------------------------ the sleep lab: a night window, brain-wave screens, two pods
regPlace('x007_lab', (el, p, t, lt) => {
  const h = has(el, ['screens', 'window']); const n = c01(kf(el.night, p, 1));
  const wave = (x0: number, w: number, y: number, k: number) => Array.from({ length: 41 }, (_, i) => `${i ? 'L' : 'M'}${(x0 + (w * i) / 40).toFixed(1)},${(y + (10 + 5 * k) * Math.sin(i * (0.9 - 0.17 * k) + t * 3 + k) * (0.5 + 0.5 * Math.sin(i * 0.23 + t * 0.9 + k * 2))).toFixed(1)}`).join(' ');
  return P(el, lt, <g>
    <Wall id="l7w" a={mix('#2E5E86', '#1C3A66', n)} b={mix('#5C9AB4', '#33688C', n)} floor={mix('#6E8CA6', '#3E5C80', n)} planks={false} />
    {Array.from({ length: 7 }, (_, r) => <line key={r} x1={-120} x2={2040} y1={-60 + r * 134} y2={-60 + r * 134} stroke="#7FC0D0" strokeWidth={3} opacity={0.16} />)}{Array.from({ length: 13 }, (_, r) => <line key={r} y1={-120} y2={860} x1={-60 + r * 170} x2={-60 + r * 170} stroke="#7FC0D0" strokeWidth={3} opacity={0.16} />)}
    <rect x={-120} y={700} width={2160} height={14} fill="#BFE6EA" opacity={0.4} />
    {Array.from({ length: 11 }, (_, i) => <line key={i} x1={960 + (i - 5) * 210} y1={882} x2={960 + (i - 5) * 340} y2={1210} stroke="#2C4468" strokeWidth={4} opacity={0.6} />)}
    {[380, 1540].map((x) => <g key={x}><rect x={x - 150} y={-20} width={300} height={24} rx={10} fill="#E8F6FF" opacity={0.9} /></g>)}
    {h('window') && <Win x={300} y={390} w={300} h={270} n={n} t={t} frame="#D3E6F0" />}
    {h('screens') && <g transform={`translate(${el.sx ?? 0},0)`}>{[[1430, 0], [1690, 1]].map(([x, j]) => <g key={j}><rect x={x - 118} y={258} width={236} height={190} rx={14} fill="#0F1C3E" stroke="#BCD4E6" strokeWidth={10} />{[0, 1, 2].map((i) => <path key={i} d={wave(x - 98, 196, 300 + i * 52, i + j * 1.5)} stroke={[C.aqua, C.lemon, C.flamingo][(i + j) % 3]} strokeWidth={5} fill="none" strokeLinejoin="round" />)}<rect x={x - 10} y={448} width={20} height={36} fill="#BCD4E6" /></g>)}<rect x={1290} y={484} width={540} height={18} rx={6} fill="#D3E6F0" /></g>}
    {h('bench') && <g transform={`translate(${el.hx ?? 960},0)`}><rect x={-470} y={740} width={940} height={26} rx={8} fill="#E8F6FF" /><rect x={-450} y={766} width={900} height={124} fill="#7FA6C4" />{[0, 1, 2, 3, 4].map((i) => <rect key={i} x={-440 + i * 178} y={778} width={168} height={102} rx={6} fill="#6A92B2" />)}</g>}
  </g>);
});

// ------------------------------------------------------------------ the animal lab in Chicago, 1980s
regPlace('x007_oldlab', (el, p, t, lt) => {
  const h = has(el, ['shelf', 'clock']);
  return P(el, lt, <g>
    <Wall id="o7w" a="#2F5570" b="#5F93A0" floor="#80604C" planks={false} />
    <rect x={-120} y={560} width={2160} height={304} fill="#A8CBBE" />{Array.from({ length: 5 }, (_, r) => <line key={r} x1={-120} x2={2040} y1={560 + r * 62} y2={560 + r * 62} stroke="#8DB3A6" strokeWidth={4} />)}{Array.from({ length: 34 }, (_, i) => <line key={i} x1={-110 + i * 64} x2={-110 + i * 64} y1={560} y2={864} stroke="#8DB3A6" strokeWidth={4} />)}
    <rect x={-120} y={546} width={2160} height={18} fill="#C9B07A" />
    {[330, 1590].map((x) => <g key={x}><rect x={x - 6} y={-120} width={12} height={150} fill="#2B3542" /><path d={`M${x - 90},70 Q${x - 80},14 ${x},14 Q${x + 80},14 ${x + 90},70Z`} fill="#C9B07A" /><Glow id={`o7g${x}`} x={x} y={90} r={260} c="#FFE9A8" o={0.26} /></g>)}
    {h('shelf') && <Shelf x={1650} y={380} w={320} h={300} rows={2} wood="#7E6248" />}
    {h('clock') && <g transform="translate(300,300)"><circle r={74} fill={ST} stroke="#2B3542" strokeWidth={10} />{Array.from({ length: 12 }, (_, i) => <line key={i} y1={-60} y2={-50} stroke="#2B3542" strokeWidth={5} transform={`rotate(${i * 30})`} />)}<line y2={-34} stroke="#2B3542" strokeWidth={8} strokeLinecap="round" transform={`rotate(${t * 12})`} /><line y2={-52} stroke={C.red} strokeWidth={5} strokeLinecap="round" transform={`rotate(${t * 144})`} /><circle r={7} fill="#2B3542" /></g>}
    {h('bench') && <g transform={`translate(${el.hx ?? 1180},0)`}><rect x={-430} y={776} width={860} height={26} rx={6} fill="#A87C54" /><rect x={-404} y={802} width={28} height={90} fill="#7E5C40" /><rect x={376} y={802} width={28} height={90} fill="#7E5C40" /></g>}
  </g>);
});

// ------------------------------------------------------------------ the motorway at night. speed px/s, day 0..1, lights 0..1
regPlace('x007_motorway', (el, p, t, lt) => {
  const d = c01(kf(el.day, p, 0)), off = kf(el.dist, p, 0) + t * (el.speed ?? 0); const [a, b] = skyAt(d);
  return P(el, lt, <g>
    <defs><linearGradient id="m7s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={mix(b, '#7A5CC0', 0.25)} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={900} fill="url(#m7s)" />
    {Array.from({ length: 70 }, (_, i) => <circle key={i} cx={-110 + 2140 * rnd(i, 3)} cy={-110 + 620 * rnd(i, 4)} r={1.5 + 2.2 * rnd(i, 5)} fill={C.paper} opacity={(1 - d) * (0.4 + 0.5 * Math.abs(Math.sin(t * 0.8 + i)))} />)}
    <g opacity={1 - d}><circle cx={1560} cy={210} r={64} fill="#F6EFD8" /><circle cx={1540} cy={226} r={13} fill="#DDD3B6" /><circle cx={1584} cy={190} r={9} fill="#DDD3B6" /></g>
    {Array.from({ length: 26 }, (_, i) => { const x = ((((i * 104 - off * 0.06) % 2704) + 2704) % 2704) - 300, bh = 90 + 190 * rnd(i, 8); return <g key={i} transform={`translate(${x},${726 - bh})`}><rect width={96} height={bh + 20} fill={mix('#232C68', '#7D97C4', d)} />{Array.from({ length: 6 }, (_, j) => rnd(i * 7 + j, 9) > 0.4 && <rect key={j} x={16 + (j % 2) * 38} y={18 + Math.floor(j / 2) * 40} width={24} height={20} rx={3} fill={C.lemon} opacity={0.75} />)}</g>; })}
    <path d={`M-120,742 Q400,${700} 960,728 T2040,712 V800 H-120Z`} fill={mix('#2B4A6A', '#5FA67C', d)} />
    {Array.from({ length: 14 }, (_, i) => { const x = ((((i * 190 - off * 0.5) % 2660) + 2660) % 2660) - 260; return <rect key={i} x={x} y={730} width={14} height={60} rx={4} fill="#C9CCDA" />; })}<rect x={-120} y={738} width={2160} height={18} rx={6} fill="#DCE2F2" />
    <rect x={-120} y={786} width={2160} height={420} fill={mix('#3A4270', '#6A7492', d)} /><rect x={-120} y={786} width={2160} height={12} fill="#DCE2F2" opacity={0.8} />
    {Array.from({ length: 11 }, (_, i) => { const x = ((((i * 240 - off) % 2640) + 2640) % 2640) - 300; return <path key={i} d={`M${x},896 H${x + 130} L${x + 122},914 H${x - 8}Z`} fill={C.lemon} />; })}
    {[3, 4].map((k) => { const x = ((((k * 660 - off * 0.9) % 2640) + 2640) % 2640) - 300; return <g key={k}><rect x={x} y={330} width={12} height={460} fill="#C9CCDA" /><path d={`M${x + 6},334 H${x + 96}`} stroke="#C9CCDA" strokeWidth={10} /><rect x={x + 74} y={334} width={54} height={14} rx={7} fill={C.lemon} /><Glow id={`m7l${k}`} x={x + 100} y={360} r={190} c={C.lemon} o={0.3 * (1 - d)} /></g>; })}
  </g>);
});

// ------------------------------------------------------------------ inside the head: soft folds and a net of cells. off 0..1: groups of cells go out
regPlace('x007_head', (el, p, t, lt) => {
  const off = c01(kf(el.off, p, 0)), warm = c01(kf(el.warm, p, 0));
  const pt = (i: number): [number, number] => [-80 + (i % 12) * 190 + 80 * rnd(i, 21) + 8 * Math.sin(t * 0.5 + i), 235 + Math.floor(i / 12) * 185 + 90 * rnd(i, 22) + 8 * Math.cos(t * 0.4 + i)];
  const N = 48, on = (i: number) => { const g = Math.floor((i % 12) / 3) + 4 * Math.floor(i / 24); return rnd(g, 23) < off ? c01(0.5 + 2.2 * Math.sin(t * 0.9 + g * 1.9)) : 1; };
  return P(el, lt, <g>
    <defs><radialGradient id="h7b" cx="50%" cy="45%" r="75%"><stop offset={0} stopColor={mix('#6A3E98', '#A2466E', warm)} /><stop offset={1} stopColor={mix('#2C1F62', '#4A1F52', warm)} /></radialGradient></defs>
    <rect x={-120} y={-120} width={2160} height={1330} fill="url(#h7b)" />
    {[0, 1, 2, 3, 4].map((i) => <path key={i} d={`M-120,${90 + i * 190} C300,${20 + i * 190 + 24 * Math.sin(t * 0.3 + i)} 560,${200 + i * 190} 960,${100 + i * 190} S1660,${20 + i * 190} 2040,${120 + i * 190 + 20 * Math.sin(t * 0.25 + i)}`} fill="none" stroke={mix('#8450B0', '#C2587E', warm)} strokeWidth={34} strokeLinecap="round" opacity={0.28} />)}
    {Array.from({ length: N }, (_, i) => { const [x, y] = pt(i); return [i % 12 < 11 ? i + 1 : -1, i + 12 < N ? i + 12 : -1].map((j) => { if (j < 0) return null; const [u, v] = pt(j); return <path key={i + '-' + j} d={`M${x},${y} Q${(x + u) / 2 + 26},${(y + v) / 2 - 24} ${u},${v}`} fill="none" stroke="#C9A6F0" strokeWidth={4} opacity={0.16 + 0.12 * Math.min(on(i), on(j))} />; }); })}
    {Array.from({ length: N }, (_, i) => { const [x, y] = pt(i), k = on(i), u = (t * 0.45 + rnd(i, 24)) % 1; const [a, b] = pt(i % 12 < 11 ? i + 1 : i); return <g key={i}>{k > 0.05 && <circle cx={x} cy={y} r={30} fill={C.lemon} opacity={0.1 * k} />}<circle cx={x} cy={y} r={11} fill={mix('#7A62A8', '#FFE38A', k)} />{k > 0.6 && i % 3 === 0 && <circle cx={x + (a - x) * u} cy={y + (b - y) * u - 14 * Math.sin(u * Math.PI)} r={5} fill={C.paper} opacity={0.75} />}</g>; })}
    <path d={`M-120,884 Q300,862 760,878 T1500,872 T2040,880 V1200 H-120Z`} fill={mix('#54307E', '#7E3660', warm)} /><path d={`M-120,884 Q300,862 760,878 T1500,872 T2040,880`} fill="none" stroke={mix('#A878D8', '#E88AA8', warm)} strokeWidth={8} />
  </g>);
});

// ------------------------------------------------------------------ the science fair hall (1964)
regPlace('x007_fair', (el, p, t, lt) => P(el, lt, <g>
  <Wall id="s7w" a="#5C3B6E" b="#A35F6C" floor="#C98B5C" />
  {Array.from({ length: 5 }, (_, i) => <g key={i} transform={`translate(${[130, 500, 1420, 1790, 1790][i]},430)`} opacity={i > 3 ? 0 : 1}><rect x={-100} y={-96} width={200} height={190} rx={10} fill="#F0B27A" opacity={0.85} /><path d="M0,-96 V94 M-100,0 H100" stroke="#7A4660" strokeWidth={9} /><rect x={-100} y={-96} width={200} height={190} rx={10} fill="none" stroke="#7A4660" strokeWidth={14} /></g>)}
  {Array.from({ length: 28 }, (_, i) => { const x = -110 + i * 80, y = 212 + 34 * Math.sin((i % 7) / 7 * Math.PI); return <path key={i} d={`M${x},${y} H${x + 64} L${x + 32 + 5 * Math.sin(t * 1.6 + i)},${y + 58}Z`} fill={[C.lemon, C.aqua, C.flamingo, C.cobalt][i % 4]} />; })}
  <path d={'M-120,208 ' + Array.from({ length: 4 }, (_, i) => `q280,72 560,0`).join(' ')} fill="none" stroke={ST} strokeWidth={5} opacity={0.6} />
  {[[230, C.aqua], [1720, C.cobalt]].map(([x, c]: any, i) => <g key={i} transform={`translate(${x},0)`} opacity={0.9}><rect x={-130} y={730} width={260} height={20} rx={5} fill="#8A5A3C" /><rect x={-118} y={750} width={236} height={136} fill={mix(c, '#7A4660', 0.45)} /><path d={i ? 'M-70,730 L-20,620 L30,730Z M20,730 V650 H64 V730Z' : 'M-60,730 v-70 a30,30 0 0 1 60,0 v70Z M30,730 l30,-90 l30,90Z'} fill={mix(c, C.paper, 0.35)} /></g>)}
</g>));

// ------------------------------------------------------------------ a court near the sea at sunset: Randy and the ball
regPlace('x007_court', (el, p, t, lt) => P(el, lt, <g>
  <defs><linearGradient id="c7s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor="#3B3A8C" /><stop offset={0.55} stopColor="#C2587E" /><stop offset={1} stopColor="#F7A45C" /></linearGradient></defs>
  <rect x={-120} y={-120} width={2160} height={900} fill="url(#c7s)" /><circle cx={470} cy={560} r={110} fill="#FFD36A" /><circle cx={470} cy={560} r={170} fill="#FFD36A" opacity={0.2} />
  <rect x={-120} y={650} width={2160} height={90} fill="#4A64B4" />{Array.from({ length: 12 }, (_, i) => <rect key={i} x={380 + 60 * rnd(i, 3) - 40 + 10 * Math.sin(t + i)} y={660 + i * 6} width={70 + 60 * rnd(i, 4)} height={4} rx={2} fill="#FFD36A" opacity={0.7} />)}
  {[[150, 0.95], [980, 0.62], [1790, 1.05]].map(([x, s], i) => <g key={i} transform={`translate(${x},742) scale(${s})`}><path d="M-10,0 Q14,-190 -4,-380 L14,-380 Q34,-190 16,0Z" fill="#4A2C50" />{[-160, -120, -80, -40, -5, 35].map((a, j) => <path key={j} d="M0,0 Q70,-46 165,16 Q74,-10 0,14Z" fill="#2F5C5C" transform={`translate(6,-380) rotate(${a + 40 + 3 * Math.sin(t * 1.1 + j + i)})`} />)}</g>)}
  <rect x={-120} y={736} width={2160} height={480} fill="#8E4A56" /><rect x={-120} y={736} width={2160} height={12} fill="#F0C09A" /><path d="M760,1200 L960,748 H1500 L1700,1200" fill="none" stroke="#F0C09A" strokeWidth={9} opacity={0.75} /><ellipse cx={1230} cy={940} rx={250} ry={56} fill="none" stroke="#F0C09A" strokeWidth={9} opacity={0.75} />
</g>));

// ------------------------------------------------------------------ a street of houses. day 0..1; the windows light up at night
regPlace('x007_street', (el, p, t, lt) => {
  const d = c01(kf(el.day, p, 0)); const [a, b] = skyAt(d); const h = has(el, ['houses']);
  return P(el, lt, <g>
    <defs><linearGradient id="t7s" x1={0} y1={0} x2={0} y2={1}><stop offset={0} stopColor={a} /><stop offset={1} stopColor={b} /></linearGradient></defs>
    <rect x={-120} y={-120} width={2160} height={1010} fill="url(#t7s)" />
    {Array.from({ length: 60 }, (_, i) => <circle key={i} cx={-110 + 2140 * rnd(i, 13)} cy={-110 + 560 * rnd(i, 14)} r={1.5 + 2.2 * rnd(i, 15)} fill={C.paper} opacity={c01(1 - d * 1.8) * (0.4 + 0.5 * Math.abs(Math.sin(t * 0.8 + i)))} />)}
    <g transform={`translate(${el.mx ?? 1640},${190 + 700 * d})`}><circle r={62} fill="#F6EFD8" /><circle cx={-16} cy={14} r={12} fill="#DDD3B6" /><circle cx={22} cy={-18} r={9} fill="#DDD3B6" /></g>
    <circle cx={el.mx ?? 1640} cy={1010 - 810 * d} r={66} fill={C.lemon} />
    <path d="M-120,760 Q260,640 700,730 T1500,700 T2040,740 V900 H-120Z" fill={mix('#27346E', '#6FB08E', d)} />
    {h('houses') && Array.from({ length: 6 }, (_, i) => { const x = 150 + i * 324, w = 236, hh = 170 + 60 * rnd(i, 16), c = [C.flamingo, C.aqua, C.tangerine, C.grape, C.cobalt, C.lemon][i]; const body = mix(mix(c, '#2B2A66', 0.62), mix(c, ST, 0.4), d); return <g key={i} transform={`translate(${x},884)`}><rect x={-w / 2} y={-hh} width={w} height={hh} fill={body} /><path d={`M${-w / 2 - 20},${-hh} L0,${-hh - 90} L${w / 2 + 20},${-hh}Z`} fill={mix('#3A2A5C', '#A35F4C', d)} /><rect x={-22} y={-78} width={44} height={78} rx={6} fill={mix('#3A2A5C', '#7E4A3C', d)} />{[-1, 1].map((s) => <g key={s}><rect x={s * 74 - 27} y={-hh + 34} width={54} height={56} rx={5} fill={mix(rnd(i * 2 + s, 17) > 0.3 ? '#FFE08A' : '#3A3A78', '#CDE8F4', d)} /><path d={`M${s * 74},${-hh + 34} v56 M${s * 74 - 27},${-hh + 62} h54`} stroke={mix('#3A2A5C', ST, d)} strokeWidth={5} /></g>)}</g>; })}
    <rect x={-120} y={880} width={2160} height={330} fill={mix('#3A3F78', '#8E93A8', d)} /><rect x={-120} y={880} width={2160} height={16} fill={mix('#6A70B0', '#D9DCE8', d)} />
  </g>);
});

// ================================================================== props for draft 3
const num = (v: any, p: number, d: number) => kf(v, p, d) as number;
const reg = (name: string, fn: (el: any, p: number, t: number, lt: number) => React.ReactNode) => registerElement(name, (el, p, t, lt) => S(fn(el, p, t, lt)));

/** A brain scanner: a ring with a table; on 0..1 = light runs around the ring. The bed slides in with k. */
reg('x007_scan', (el, p, t) => {
  const on = c01(num(el.on, p, 0)), k = c01(num(el.k, p, 1));
  return <g>
    <rect x={-70} y={190} width={140} height={150} rx={14} fill="#A9C4D8" />
    <circle r={250} fill="#E8F2F8" /><circle r={250} fill="none" stroke="#BCD4E6" strokeWidth={14} /><circle r={140} fill="#14264C" />
    {Array.from({ length: 24 }, (_, i) => <circle key={i} cx={196 * Math.cos(i * Math.PI / 12)} cy={196 * Math.sin(i * Math.PI / 12)} r={12} fill={mix('#BCD4E6', C.lemon, on * c01(Math.cos(t * 3 - i * Math.PI / 12) * 1.6))} />)}
    <rect x={-120 - 380 * (1 - 0.35 * k)} y={74} width={460} height={34} rx={17} fill="#8FB4CC" />
  </g>;
});

/** A sticky protein: k 0..1 = how many clumps there are; they drift in and stick together. */
reg('x007_clump', (el, p, t) => {
  const k = c01(num(el.k, p, 1)), n = el.n ?? 26, w = el.w ?? 420;
  return <g>{Array.from({ length: n }, (_, i) => {
    const u = ez(c01(k * n * 1.02 - i)); if (u <= 0) return null; const a = rnd(i, 41) * 6.28, r = w * 0.42 * Math.sqrt(rnd(i, 42));
    const x = r * Math.cos(a) * (2.2 - 1.2 * u) + 5 * Math.sin(t * 0.8 + i), y = r * 0.72 * Math.sin(a) * (2.2 - 1.2 * u) + 5 * Math.cos(t * 0.7 + i);
    return <g key={i} transform={`translate(${x},${y}) rotate(${i * 47 + 10 * Math.sin(t * 0.6 + i)})`} opacity={u}><path d="M-34,0 q8,-18 17,0 t17,0 t17,0 t17,0" fill="none" stroke={['#C9F26B', '#8FD94A', '#E6F78A'][i % 3]} strokeWidth={15} strokeLinecap="round" /></g>;
  })}</g>;
});

/** A football pitch from the side of the road, with the distance travelled: k 0..1 fills it. */
reg('x007_pitch', (el, p, t) => {
  const k = c01(num(el.k, p, 0)), w = el.w ?? 1200, h = el.h ?? 240;
  return <g>
    <rect x={-w / 2} y={-h / 2} width={w} height={h} rx={14} fill="#2F9E62" />{Array.from({ length: 6 }, (_, i) => <rect key={i} x={-w / 2 + i * w / 6} y={-h / 2} width={w / 12} height={h} fill="#37AF6E" />)}
    <rect x={-w / 2 + 14} y={-h / 2 + 14} width={w - 28} height={h - 28} fill="none" stroke={C.paper} strokeWidth={6} /><path d={`M0,${-h / 2 + 14} V${h / 2 - 14}`} stroke={C.paper} strokeWidth={6} /><circle r={h * 0.22} fill="none" stroke={C.paper} strokeWidth={6} />
    {[-1, 1].map((s) => <path key={s} d={`M${s * (w / 2 - 14)},${-h * 0.27} H${s * (w / 2 - 120)} V${h * 0.27} H${s * (w / 2 - 14)}`} fill="none" stroke={C.paper} strokeWidth={6} />)}
    <rect x={-w / 2} y={-h / 2} width={Math.max(0.1, w * 0.9 * k)} height={h} rx={14} fill={C.lemon} opacity={0.5} />{k > 0.01 && <path d={`M${-w / 2 + w * 0.9 * k},${-h / 2 - 20} V${h / 2 + 20}`} stroke={C.lemon} strokeWidth={10} strokeLinecap="round" />}
  </g>;
});

/** A virus: a spiky ball without a face. */
reg('x007_virus', (el, p, t) => <g transform={`scale(${num(el.s, p, 100) / 100}) rotate(${t * 14 + (el.seed ?? 0) * 40})`}>
  {Array.from({ length: 10 }, (_, i) => <g key={i} transform={`rotate(${i * 36})`}><rect x={-6} y={-92} width={12} height={40} fill="#5FBF5A" /><circle cy={-94} r={14 + 2 * Math.sin(t * 3 + i)} fill="#A8E05F" /></g>)}
  <circle r={62} fill="#6FCB64" /><circle cx={-20} cy={-14} r={12} fill="#4FA850" /><circle cx={22} cy={10} r={16} fill="#4FA850" /><circle cx={-8} cy={30} r={9} fill="#4FA850" />
</g>);

/** A hospital with its lights on. */
reg('x007_hospital', (el, p, t) => <g>
  <rect x={-230} y={-300} width={460} height={300} rx={10} fill="#E3ECF6" /><rect x={-90} y={-380} width={180} height={380} rx={10} fill="#F6F9FD" />
  <circle cy={-300} r={52} fill={C.red} /><path d="M-10,-334 h20 v24 h24 v20 h-24 v24 h-20 v-24 h-24 v-20 h24Z" fill={C.paper} />
  {[-1, 1].map((s) => [0, 1, 2].map((r) => [0, 1].map((c) => <rect key={`${s}${r}${c}`} x={s * (126 + c * 52) - 18} y={-272 + r * 84} width={36} height={50} rx={5} fill={Math.sin(t * 0.7 + r * 2 + c + s) > -0.75 ? '#FFE08A' : '#8FB0CC'} />)))}
  {[-1, 0, 1].map((c) => <rect key={c} x={c * 52 - 18} y={-222} width={36} height={50} rx={5} fill="#FFE08A" />)}<rect x={-46} y={-110} width={92} height={110} rx={8} fill="#7FB4D8" /><path d="M0,-110 V0" stroke="#E3ECF6" strokeWidth={6} />
</g>);

/** n studies fly in and lie in rows; hi 0..1 draws the same wave on every one of them. */
reg('x007_papers', (el, p, t) => {
  const n = el.n ?? 21, cols = el.cols ?? 7, k = c01(num(el.k, p, 1)), hi = c01(num(el.hi, p, 0));
  return <g>{Array.from({ length: n }, (_, i) => {
    const u = ez(c01(k * (n + 5) / 5 - i / 5)); if (u <= 0) return null; const x = ((i % cols) - (cols - 1) / 2) * 150, y = (Math.floor(i / cols) - (n / cols - 1) / 2) * 170;
    return <g key={i} transform={`translate(${x + (1 - u) * (i % 2 ? 900 : -900)},${y - (1 - u) * 300 + 3 * Math.sin(t * 1.3 + i)}) rotate(${(1 - u) * 60 + 2 * Math.sin(t * 0.8 + i * 2)})`}><rect x={-56} y={-72} width={112} height={144} rx={8} fill={C.paper} /><rect x={-42} y={-58} width={62} height={10} rx={5} fill={[C.cobalt, C.flamingo, C.grape, C.tangerine][i % 4]} />{[0, 1, 2].map((j) => <rect key={j} x={-42} y={-38 + j * 14} width={j === 2 ? 50 : 84} height={6} rx={3} fill={C.ink} opacity={0.3} />)}
      <path d="M-42,44 C-20,44 -14,20 0,28 S26,4 42,8" fill="none" stroke={C.flamingo} strokeWidth={8} strokeLinecap="round" pathLength={1} strokeDasharray={`${ez(c01(hi * 2 - i / n))} 2`} opacity={hi * 2 - i / n > 0.01 ? 1 : 0} /></g>;
  })}</g>;
});

/** A family tree of pawns; ill 0..1 lights the line that carries the illness. */
reg('x007_family', (el, p, t) => {
  const ill = c01(num(el.ill, p, 0)); const N: [number, number, number][] = [[-70, -190, 1], [70, -190, 0], [-240, 0, 0], [0, 0, 2], [240, 0, 0], [-90, 190, 0], [90, 190, 3]];
  const pawn = (x: number, y: number, c: string, i: number) => <g key={i} transform={`translate(${x},${y + 3 * Math.sin(t * 1.4 + i)})`}><path d="M-34,50 Q-36,-8 0,-12 Q36,-8 34,50Z" fill={c} /><circle cy={-34} r={26} fill={c} /></g>;
  return <g><path d="M-40,-170 H40 M0,-170 V-95 M-240,-60 V-95 H240 V-60 M0,-95 V-60 M0,40 V98 M-90,135 V98 H90 V135" fill="none" stroke={C.paper} strokeWidth={8} strokeLinecap="round" />
    {N.map(([x, y, g], i) => pawn(x, y, g ? mix('#6FA3E0', C.flamingo, ez(c01(ill * 3 - (g - 1)))) : '#6FA3E0', i))}</g>;
});

/** A camera picture: corner marks and a red recording dot (used around a cast member in a car). */
reg('x007_viewfinder', (el, p, t) => { const w = el.w ?? 700, h = el.h ?? 420; return <g>{[[-1, -1], [1, -1], [1, 1], [-1, 1]].map(([a, b], i) => <path key={i} d={`M${a * (w / 2 - 70)},${b * h / 2} H${a * w / 2} V${b * (h / 2 - 70)}`} fill="none" stroke={C.paper} strokeWidth={12} strokeLinecap="round" />)}<circle cx={-w / 2 + 44} cy={-h / 2 + 44} r={15} fill={C.red} opacity={0.55 + 0.45 * Math.sin(t * 4)} /></g>; });

/** Loose shapes that slowly bend and slide, as things do when you have been awake too long. k 0..1. */
reg('x007_warps', (el, p, t) => { const k = c01(num(el.k, p, 1)); return <g opacity={ez(k)}>{Array.from({ length: 7 }, (_, i) => { const x = -620 + i * 205, y = (i % 2 ? 70 : -70) + 26 * Math.sin(t * 0.9 + i); const c = [C.aqua, C.lemon, C.flamingo, C.tangerine][i % 4]; const a = 18 * k * Math.sin(t * 1.3 + i * 1.7); return <g key={i} transform={`translate(${x},${y}) skewX(${a}) scale(${1 + 0.14 * k * Math.sin(t * 1.1 + i)},${1 - 0.14 * k * Math.sin(t * 1.1 + i)})`} fill="none" stroke={c} strokeWidth={12} strokeLinejoin="round">{i % 3 === 0 ? <rect x={-48} y={-48} width={96} height={96} rx={10} /> : i % 3 === 1 ? <circle r={52} /> : <path d="M0,-56 L56,46 H-56Z" />}</g>; })}</g>; });
