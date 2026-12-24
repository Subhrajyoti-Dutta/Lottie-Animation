// Channel logo v3: planets with a flat Saturn ring, 800 x 800, no letters.
// Colours, eye shape, smile and blush follow docs/previews/phase1/src/cast.mjs.
const D='#070B1C',INK='#121831',P='#F6F2E9',FL='#FF5FA8',TA='#FF7F2A',GR='#8E5BFF',AQ='#2ED8B6',LE='#FFCB2E',CO='#3D7BFF';
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
const shade=c=>mix(c,D,.3);
const X=400,Y=400,R=228;
const line=(d,w=18)=>`<path d="${d}" fill="none" stroke="${INK}" stroke-width="${w}" stroke-linecap="round"/>`;
/** Cast eye: wide stadium, pupil as tall as the eye, two shines. */
const eye=(id,x,y,g=0,rx=66,ry=43)=>`<clipPath id="${id}"><rect x="${x-rx}" y="${y-ry}" width="${2*rx}" height="${2*ry}" rx="${ry}"/></clipPath><g clip-path="url(#${id})"><rect x="${x-rx}" y="${y-ry}" width="${2*rx}" height="${2*ry}" fill="${P}"/><circle cx="${x+g}" cy="${y}" r="${ry}" fill="${INK}"/><circle cx="${x+g+17}" cy="${y-18}" r="14" fill="${P}"/><circle cx="${x+g-18}" cy="${y+16}" r="7" fill="${P}"/></g>`;
const dot=(x,y)=>`<ellipse cx="${x}" cy="${y}" rx="30" ry="38" fill="${INK}"/><circle cx="${x+10}" cy="${y-14}" r="11" fill="${P}"/>`;
const closed=(x,y,w=46,h=46)=>line(`M${x-w},${y+14} Q${x},${y-h} ${x+w},${y+14}`,20);
const cheeks=(y,dx=150)=>[-1,1].map(s=>`<ellipse cx="${X+s*dx}" cy="${y}" rx="36" ry="21" fill="#FF8DB4"/>`).join('');
/** The cast's open smile: round bottom, tongue, never teeth. */
const smile=(id,x,y,w=52,h=50)=>{const d=`M${x-w},${y} Q${x-w},${y-10} ${x-w+13},${y-10} Q${x},${y-3} ${x+w-13},${y-10} Q${x+w},${y-10} ${x+w},${y} Q${x+w*.92},${y+h} ${x},${y+h} Q${x-w*.92},${y+h} ${x-w},${y} Z`;return `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="${INK}"/><g clip-path="url(#${id})"><ellipse cx="${x+6}" cy="${y+h}" rx="${w*.62}" ry="${h*.42}" fill="#FF8FC8"/></g>`;};
const grin=(x,y,w=40,h=44)=>line(`M${x-w},${y} Q${x},${y+h} ${x+w},${y}`,18);

/** Flat Saturn ring: two bands with a dark gap, centred on the planet.
 *  Bands are [outer, inner] radii; K squashes them into the tilted view. */
const K=.35,BANDS=[[372,318],[307,258]];
const half=(o,i,s,c)=>`<path d="M${X-o},${Y} A${o},${o*K} 0 0 ${s} ${X+o},${Y} L${X+i},${Y} A${i},${i*K} 0 0 ${1-s} ${X-i},${Y} Z" fill="${c}" stroke="${c}" stroke-width="2"/>`;
function planet(id,{bg,body,ring,tilt=-14,face='',mark='',extra=''}){
  const cols=[ring,mix(ring,P,.45)];
  const ringHalf=s=>BANDS.map(([o,i],n)=>half(o,i,s,cols[n])).join('');
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800"><rect width="800" height="800" fill="${bg}"/>${extra}<g transform="rotate(${tilt} 400 400)">${ringHalf(1)}<clipPath id="${id}-b"><circle cx="${X}" cy="${Y}" r="${R}"/></clipPath><circle cx="${X}" cy="${Y}" r="${R}" fill="${mix(body,D,.2)}"/><g clip-path="url(#${id}-b)"><circle cx="${X+28}" cy="${Y-24}" r="${R}" fill="${body}"/>${mark}<path d="M${X-372},${Y+22} A372,${372*K} 0 0 0 ${X+372},${Y+22} L${X+258},${Y+22} A258,${258*K} 0 0 1 ${X-258},${Y+22} Z" fill="${mix(body,D,.3)}"/></g>${face}${ringHalf(0)}</g></svg>`;
}
const E=Y-78,M=Y-6;
const star=(x,y,r,c)=>{let d='';for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,q=i%2?r*.36:r;d+=`${i?'L':'M'}${(x+Math.cos(a)*q).toFixed(1)},${(y+Math.sin(a)*q).toFixed(1)} `;}return `<path d="${d}Z" fill="${c}" stroke="${c}" stroke-width="10" stroke-linejoin="round"/>`;};
const bands=c=>`<path d="M100,238 Q400,318 700,238 L700,290 Q400,372 100,290 Z" fill="${c}"/><path d="M100,350 Q400,436 700,350 L700,376 Q400,464 100,376 Z" fill="${c}"/>`;
export const LOGOS={
 'smiling':planet('a',{bg:LE,body:CO,ring:TA,face:cheeks(M-6)+eye('a1',X-92,E)+eye('a2',X+92,E)+smile('a3',X,M)}),
 'dot-eyes':planet('b',{bg:LE,body:CO,ring:FL,face:cheeks(M-10,146)+dot(X-88,E+6)+dot(X+88,E+6)+grin(X,M-4,38,36)}),
 'happy-closed':planet('c',{bg:GR,body:LE,ring:FL,face:cheeks(M-10)+closed(X-94,E)+closed(X+94,E)+smile('c3',X,M-4,48,48)}),
 'winking':planet('d',{bg:FL,body:AQ,ring:LE,face:cheeks(M-6)+eye('d1',X-92,E)+closed(X+94,E,48,34)+smile('d3',X,M,52,50)}),
 'curious':planet('e',{bg:GR,body:AQ,ring:LE,face:cheeks(M-6)+eye('e1',X-84,E-6,18)+eye('e2',X+100,E-6,18)+grin(X+8,M-2,34,34),extra:star(620,142,42,LE)}),
 'no-face':planet('f',{bg:LE,body:CO,ring:TA,mark:bands(mix(CO,P,.32))}),
};
// node saturn.mjs <outdir> writes the SVGs
if(process.argv[2]&&process.argv[1].endsWith('saturn.mjs')){const fs=await import('node:fs');for(const [k,v] of Object.entries(LOGOS))fs.writeFileSync(`${process.argv[2]}/${k}.svg`,v);}
