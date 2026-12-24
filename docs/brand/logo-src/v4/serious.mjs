// Channel logo v4: serious, face-free Saturn marks on violet, 800 x 800, no letters.
// Built from the two v3 favourites (gold on violet, mint on violet). Light from the top-right.
const D='#070B1C',P='#F6F2E9',TA='#FF7F2A',GR='#8E5BFF',AQ='#2ED8B6',LE='#FFCB2E';
const V='#6A3DE0',DV='#3A2191'; // violet and deep violet backgrounds
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
const X=400,Y=400;
const circ=(x,y,r,c)=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}"/>`;
/** Half of a flat ring band (s: 1 = behind the planet, 0 = in front). */
const half=(o,i,k,s,c,Y=400)=>`<path d="M${X-o},${Y} A${o},${o*k} 0 0 ${s} ${X+o},${Y} L${X+i},${Y} A${i},${i*k} 0 0 ${1-s} ${X-i},${Y} Z" fill="${c}" stroke="${c}" stroke-width="2"/>`;
const ring=(bands,k,s)=>bands.map(([o,i,c])=>half(o,i,k,s,c)).join('');
const svg=(bg,tilt,inner)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 800 800"><rect width="800" height="800" fill="${bg}"/><g transform="rotate(${tilt} 400 400)">${inner}</g></svg>`;
const clip=(id,r,inner,x=X,y=Y)=>`<clipPath id="${id}"><circle cx="${x}" cy="${y}" r="${r}"/></clipPath><g clip-path="url(#${id})">${inner}</g>`;
const band=(y,h,c,s=70)=>`<path d="M60,${y} Q400,${y+s} 740,${y} L740,${y+h} Q400,${y+h+s} 60,${y+h} Z" fill="${c}"/>`;

/** Shaded planet: three flat tones, cloud bands, and the ring's shadow. */
function saturn(id,{bg,body,bands,r=226,k=.33,tilt=-20,dark=mix(body,DV,.55)}){
  const lit=mix(body,P,.22);
  const O=bands[0][0],I=bands[bands.length-1][1];
  const day=circ(X,Y,r,body)+band(210,34,lit)+band(282,52,lit)+band(500,30,lit);
  return svg(bg,tilt,ring(bands,k,1)+clip(id,r,circ(X,Y,r,dark)+clip(id+'l',r+20,day,X+42,Y-46)+half(O,I,k,0,dark,Y+26))+ring(bands,k,0));
}
/** Lit crescent: most of the planet is in shadow. */
function crescent(id,body,b){
  const k=.31,r=228;
  return svg(V,-20,ring(b,k,1)+clip(id,r,circ(X,Y,r,body)+circ(X-74,Y+52,r+6,mix(DV,D,.45)))+ring(b,k,0));
}
/** Dark planet with a thin rim of light, like an eclipse. */
function eclipse(){
  const b=[[372,322,LE],[308,276,mix(LE,P,.5)]],k=.31,r=214;
  return svg(V,-20,ring(b,k,1)+circ(X+10,Y-9,r+17,P)+circ(X,Y,r+3,mix(DV,D,.7))+ring(b,k,0));
}
/** Two-colour mark: planet cut by its ring with even gaps. */
function mark(id){
  const k=.31,r=216,g=22,o=[[372,302,P]];
  return svg(V,-20,ring(o,k,1)+circ(X,Y,r+g,V)+circ(X,Y,r,P)+clip(id,r+g,half(372,302,k,0,V).replace('stroke-width="2"',`stroke-width="${2*g}"`))+ring(o,k,0));
}
export const LOGOS={
  'mint-planet':saturn('a',{bg:V,body:AQ,bands:[[372,322,LE],[310,264,mix(LE,P,.5)]]}),
  'gold-planet':saturn('b',{bg:V,body:LE,bands:[[372,322,P],[310,264,mix(P,GR,.35)]],dark:mix(mix(LE,TA,.75),DV,.18)}),
  'mint-crescent':crescent('c',AQ,[[372,322,LE],[310,266,mix(LE,P,.5)]]),
  'gold-crescent':crescent('d',LE,[[372,322,P],[310,266,mix(P,GR,.35)]]),
  'eclipse':eclipse(),
  'two-colour':mark('f'),
};
// node serious.mjs <outdir> writes the SVGs
if(globalThis.process?.argv[2]&&process.argv[1].endsWith('serious.mjs')){const fs=await import('node:fs');for(const [k,v] of Object.entries(LOGOS))fs.writeFileSync(`${process.argv[2]}/${k}.svg`,v);}
