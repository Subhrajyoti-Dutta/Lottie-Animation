// Channel logo concepts, 800 x 800, name-neutral. Colours and face rules come
// from docs/previews/phase1/src/cast.mjs (light from the top-right).
const N='#0F1630',D='#070B1C',INK='#121831',P='#F6F2E9',FL='#FF5FA8',TA='#FF7F2A',GR='#8E5BFF',AQ='#2ED8B6',LE='#FFCB2E',CO='#3D7BFF';
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
const shade=c=>mix(c,D,.3);
const wrap=(id,bg,body)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800"><defs><clipPath id="${id}-c"><rect width="800" height="800"/></clipPath></defs><g clip-path="url(#${id}-c)"><rect width="800" height="800" fill="${bg}"/>${body}</g></svg>`;
/** Stadium eye of the cast: pupil as tall as the eye, two shines. gx = gaze. */
const eye=(id,x,y,rx,ry,gx=0,pr=ry)=>`<clipPath id="${id}"><rect x="${x-rx}" y="${y-ry}" width="${2*rx}" height="${2*ry}" rx="${Math.min(rx,ry)}"/></clipPath><g clip-path="url(#${id})"><rect x="${x-rx}" y="${y-ry}" width="${2*rx}" height="${2*ry}" fill="${P}"/><circle cx="${x+gx}" cy="${y}" r="${pr}" fill="${INK}"/><circle cx="${x+gx+pr*.36}" cy="${y-pr*.4}" r="${pr*.3}" fill="${P}"/><circle cx="${x+gx-pr*.4}" cy="${y+pr*.35}" r="${pr*.14}" fill="${P}"/></g>`;
/** Shaded ball: lit from the top-right with the flat inner-shade crescent. */
const ball=(id,x,y,r,c)=>`<clipPath id="${id}"><circle cx="${x}" cy="${y}" r="${r}"/></clipPath><circle cx="${x}" cy="${y}" r="${r}" fill="${shade(c)}"/><circle cx="${x+r*.17}" cy="${y-r*.15}" r="${r}" fill="${c}" clip-path="url(#${id})"/>`;

// 1. Ringed planet peeking over its own ring
function planet(){
  const x=400,y=384,r=248,rx=338,ry=92,w=54,cy=y+82;
  const arc=(sweep,col,dy=0,extra='')=>`<path d="M${x-rx},${cy+dy} A${rx},${ry} 0 0 ${sweep} ${x+rx},${cy+dy}" fill="none" stroke="${col}" stroke-width="${w}" ${extra}/>`;
  return wrap('pl',LE,`<g transform="rotate(-13 400 400)">`+arc(1,shade(TA))+ball('pl-b',x,y,r,CO)+
   eye('pl-1',x-96,y-24,90,74,8)+eye('pl-2',x+96,y-24,90,74,8)+
   `<g clip-path="url(#pl-b)">${arc(0,shade(CO),26)}</g>`+
   arc(0,TA,0)+`<circle cx="${x-rx}" cy="${cy}" r="${w/2}" fill="${TA}"/><circle cx="${x+rx}" cy="${cy}" r="${w/2}" fill="${TA}"/></g>`);
}
// 2. Black hole with a face: dark ball, glowing halo, light disc in front
function hole(){
  const x=400,y=388,r=228,rx=326,ry=84,cy=y+100;
  const disc=(sw,c,w,dy=0)=>`<path d="M${x-rx},${cy+dy} A${rx},${ry} 0 0 ${sw} ${x+rx},${cy+dy}" fill="none" stroke="${c}" stroke-width="${w}" stroke-linecap="round"/>`;
  return wrap('bh',GR,`<g transform="rotate(-13 400 400)">`+disc(1,shade(TA),50)+
   `<circle cx="${x}" cy="${y}" r="${r+64}" fill="${FL}"/><circle cx="${x}" cy="${y}" r="${r+32}" fill="${TA}"/><circle cx="${x}" cy="${y}" r="${r}" fill="${D}"/>`+
   eye('bh-1',x-98,y-26,92,74,8)+eye('bh-2',x+98,y-26,92,74,8)+disc(0,TA,58,8)+disc(0,LE,40)+`</g>`);
}
// 3. Cut-open world, full bleed: the picture itself is the planet
function core(){
  const x=400,y=400;
  const w=(r,c)=>`<path d="M${x},${y} L${x},${y-r} A${r},${r} 0 0 1 ${x+r},${y} Z" fill="${c}"/>`;
  return wrap('cr',shade(AQ),`<circle cx="470" cy="336" r="400" fill="${AQ}"/><g>`+w(620,shade(FL))+w(372,FL)+w(290,TA)+w(212,LE)+`</g><circle cx="${x}" cy="${y}" r="156" fill="${P}"/><circle cx="${x+30}" cy="${y-30}" r="104" fill="${INK}"/><circle cx="${x+68}" cy="${y-72}" r="31" fill="${P}"/><circle cx="${x-12}" cy="${y+6}" r="14" fill="${P}"/>`);
}
// 4. Flask with a face
function flask(){
  const body='M330,150 L330,300 L150,610 Q118,690 200,690 L600,690 Q682,690 650,610 L470,300 L470,150 Z';
  return wrap('fk',FL,`<clipPath id="fk-b"><path d="${body}"/></clipPath><path d="${body}" fill="${P}" stroke="${P}" stroke-width="30" stroke-linejoin="round"/>
   <g clip-path="url(#fk-b)"><rect x="100" y="360" width="600" height="360" fill="${shade(GR)}"/><path d="M100,400 Q250,350 400,400 T720,390 L720,720 L190,720 Z" fill="${GR}"/></g>
   <rect x="290" y="112" width="220" height="56" rx="28" fill="${P}"/>`+eye('fk-1',318,530,74,56,8)+eye('fk-2',482,530,74,56,8)+
   `<circle cx="372" cy="300" r="22" fill="${GR}"/><circle cx="428" cy="235" r="15" fill="${GR}"/><path d="M360,620 Q400,655 440,620" stroke="${INK}" stroke-width="16" fill="none" stroke-linecap="round"/>`);
}
export const LOGOS={'black-hole':hole(),'cut-open-world':core(),'ringed-planet':planet(),'flask':flask()};

// node logo.mjs <outdir> writes the four SVGs
if(process.argv[2]){const fs=await import('node:fs');for(const [k,v] of Object.entries(LOGOS))fs.writeFileSync(`${process.argv[2]}/${k}.svg`,v);}
