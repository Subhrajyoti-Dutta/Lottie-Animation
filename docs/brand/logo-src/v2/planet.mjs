// Channel logo v2: friendlier ringed planets, 800 x 800, no letters.
// Colours, eye shape, smile and blush follow docs/previews/phase1/src/cast.mjs.
const D='#070B1C',INK='#121831',P='#F6F2E9',FL='#FF5FA8',TA='#FF7F2A',GR='#8E5BFF',AQ='#2ED8B6',LE='#FFCB2E',CO='#3D7BFF';
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
const shade=c=>mix(c,D,.3);
const X=400,Y=374,R=256;
const line=(d,w=18)=>`<path d="${d}" fill="none" stroke="${INK}" stroke-width="${w}" stroke-linecap="round"/>`;
/** Cast eye: wide stadium, pupil as tall as the eye, two shines. */
const eye=(id,x,y,g=0,rx=72,ry=47)=>`<clipPath id="${id}"><rect x="${x-rx}" y="${y-ry}" width="${2*rx}" height="${2*ry}" rx="${ry}"/></clipPath><g clip-path="url(#${id})"><rect x="${x-rx}" y="${y-ry}" width="${2*rx}" height="${2*ry}" fill="${P}"/><circle cx="${x+g}" cy="${y}" r="${ry}" fill="${INK}"/><circle cx="${x+g+17}" cy="${y-18}" r="14" fill="${P}"/><circle cx="${x+g-18}" cy="${y+16}" r="7" fill="${P}"/></g>`;
const dot=(x,y)=>`<ellipse cx="${x}" cy="${y}" rx="30" ry="38" fill="${INK}"/><circle cx="${x+10}" cy="${y-14}" r="11" fill="${P}"/>`;
const closed=(x,y,w=46,h=46)=>line(`M${x-w},${y+14} Q${x},${y-h} ${x+w},${y+14}`,20);
const cheeks=(y,dx=158)=>[-1,1].map(s=>`<ellipse cx="${X+s*dx}" cy="${y}" rx="36" ry="21" fill="#FF8DB4"/>`).join('');
/** The cast's open smile: round bottom, tongue, never teeth. */
const smile=(id,x,y,w=62,h=62)=>{const d=`M${x-w},${y} Q${x-w},${y-10} ${x-w+13},${y-10} Q${x},${y-3} ${x+w-13},${y-10} Q${x+w},${y-10} ${x+w},${y} Q${x+w*.92},${y+h} ${x},${y+h} Q${x-w*.92},${y+h} ${x-w},${y} Z`;return `<clipPath id="${id}"><path d="${d}"/></clipPath><path d="${d}" fill="${INK}"/><g clip-path="url(#${id})"><ellipse cx="${x+6}" cy="${y+h}" rx="${w*.62}" ry="${h*.42}" fill="#FF8FC8"/></g>`;};
const grin=(x,y,w=40,h=44)=>line(`M${x-w},${y} Q${x},${y+h} ${x+w},${y}`,18);

function planet(id,{bg,body,ring,tilt=-12,face='',mark='',extra=''}){
  const rx=334,ry=66,w=50,cy=Y+134;
  const arc=(s,c,dy=0)=>`<path d="M${X-rx},${cy+dy} A${rx},${ry} 0 0 ${s} ${X+rx},${cy+dy}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
  return `<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800"><rect width="800" height="800" fill="${bg}"/>${extra}<g transform="rotate(${tilt} 400 400)">${arc(1,shade(ring))}<clipPath id="${id}-b"><circle cx="${X}" cy="${Y}" r="${R}"/></clipPath><circle cx="${X}" cy="${Y}" r="${R}" fill="${mix(body,D,.2)}"/><g clip-path="url(#${id}-b)"><circle cx="${X+34}" cy="${Y-30}" r="${R}" fill="${body}"/>${mark}${arc(0,mix(body,D,.2),24)}</g>${face}${arc(0,ring)}</g></svg>`;
}
const E=Y-46,M=Y+34;
const star=(x,y,r,c)=>{let d='';for(let i=0;i<8;i++){const a=i*Math.PI/4-Math.PI/2,q=i%2?r*.36:r;d+=`${i?'L':'M'}${(x+Math.cos(a)*q).toFixed(1)},${(y+Math.sin(a)*q).toFixed(1)} `;}return `<path d="${d}Z" fill="${c}" stroke="${c}" stroke-width="10" stroke-linejoin="round"/>`;};
const bands=c=>`<path d="M100,250 Q400,310 700,240 L700,300 Q400,372 100,312 Z" fill="${c}"/><path d="M100,400 Q400,455 700,392 L700,424 Q400,488 100,434 Z" fill="${c}"/>`;
export const LOGOS={
 'smiling':planet('a',{bg:LE,body:CO,ring:TA,face:cheeks(M-6)+eye('a1',X-92,E)+eye('a2',X+92,E)+smile('a3',X,M)}),
 'dot-eyes':planet('b',{bg:LE,body:CO,ring:P,face:cheeks(M-12,150)+dot(X-88,E+6)+dot(X+88,E+6)+grin(X,M-6)}),
 'happy-closed':planet('c',{bg:GR,body:LE,ring:P,face:cheeks(M-10)+closed(X-94,E)+closed(X+94,E)+smile('c3',X,M-6,52,54)}),
 'winking':planet('d',{bg:FL,body:AQ,ring:LE,face:cheeks(M-6)+eye('d1',X-92,E)+closed(X+94,E,48,34)+smile('d3',X,M,58,58)}),
 'curious':planet('e',{bg:GR,body:AQ,ring:LE,face:cheeks(M-6)+eye('e1',X-84,E-6,18)+eye('e2',X+100,E-6,18)+grin(X+8,M-2,34,34),extra:star(620,150,42,LE)}),
 'no-face':planet('f',{bg:LE,body:CO,ring:TA,mark:bands(mix(CO,P,.32))}),
};
// node planet.mjs <outdir> writes the SVGs
if(process.argv[2]&&process.argv[1].endsWith('planet.mjs')){const fs=await import('node:fs');for(const [k,v] of Object.entries(LOGOS))fs.writeFileSync(`${process.argv[2]}/${k}.svg`,v);}
