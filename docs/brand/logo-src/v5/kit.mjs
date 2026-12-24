// "Edge of Why" channel kit v5: profile picture, corner watermark and banner.
// Usage: node kit.mjs . && python3 render.py *.svg
import fs from 'node:fs';
import { CAST, renderMember } from '../../../previews/phase1/src/cast.mjs';
const D='#070B1C',P='#F6F2E9',GR='#8E5BFF',AQ='#2ED8B6',LE='#FFCB2E',V='#6A3DE0',DV='#3A2191';
const mix=(a,b,t)=>'#'+[1,3,5].map(i=>Math.round(parseInt(a.slice(i,i+2),16)*(1-t)+parseInt(b.slice(i,i+2),16)*t).toString(16).padStart(2,'0')).join('');
const NIGHT=mix(DV,D,.45),SKY=mix(DV,D,.3);
const doc=(w,h,s)=>`<svg xmlns="http://www.w3.org/2000/svg" viewBox="0 0 ${w} ${h}" width="${w}" height="${h}">${s}</svg>`;
const circ=(x,y,r,c,o='')=>`<circle cx="${x}" cy="${y}" r="${r}" fill="${c}" ${o}/>`;

// ---- the mark: dark planet, gold lit edge, flat Saturn ring (centre 400,400) ----
const K=.34,R=232;
const half=(o,i,s,c)=>`<path d="M${400-o},400 A${o},${o*K} 0 0 ${s} ${400+o},400 L${400+i},400 A${i},${i*K} 0 0 ${1-s} ${400-i},400 Z" fill="${c}" stroke="${c}" stroke-width="2"/>`;
const mark=(id,{gold=LE,dark=NIGHT,bands=[[376,318,P],[308,262,mix(P,GR,.35)]]}={})=>{
  const ring=s=>bands.map(([o,i,c])=>half(o,i,s,c)).join('');
  return `<g transform="rotate(-20 400 400)">${ring(1)}<clipPath id="${id}"><circle cx="400" cy="400" r="${R}"/></clipPath>`+
    `<g clip-path="url(#${id})">${circ(400,400,R,gold)}${circ(282,484,R+6,dark)}</g>${ring(0)}</g>`;
};
const profile=doc(800,800,`<rect width="800" height="800" fill="${V}"/>`+mark('p'));

// Corner logo: white on see-through at 85%, with a dark outline and dark side so
// it reads over both dark and bright scenes. Fills its square, as YouTube shows it tiny.
const band=(s,w)=>half(376,288,s,P).replace('stroke-width="2"',`stroke-width="${w}"`);
const water=doc(800,800,`<g opacity="0.85"><g transform="translate(400 400) scale(1.04) translate(-400 -400) rotate(-20 400 400)">`+
  band(1,22).replaceAll(P,NIGHT)+band(0,22).replaceAll(P,NIGHT)+band(1,2)+
  `<clipPath id="w0"><circle cx="400" cy="400" r="${R+11}"/></clipPath><clipPath id="w1"><circle cx="400" cy="400" r="${R}"/></clipPath>`+
  circ(400,400,R+11,NIGHT)+`<g clip-path="url(#w1)">${circ(400,400,R,P)}${circ(282,484,R+6,NIGHT)}</g>`+
  `<g clip-path="url(#w0)">${band(0,22).replaceAll(P,NIGHT)}</g>${band(0,2)}</g></g>`);

// ---- banner ----
// "Edge of Why" in Inter Display ExtraBold (SIL OFL 1.1), as outlines.
const GLYPHS=[[0,'M96 0H1206V306H456V600H1149V897H456V1184H1206V1490H96Z'],[1268,'M509 -23C648 -23 758 40 813 163H814V0H1155V1490H810V914H809C742 1026 643 1079 506 1079C238 1079 52 853 52 530C52 196 232 -23 509 -23ZM605 252C479 252 401 356 401 530C401 702 479 805 605 805C735 805 824 697 824 530C824 361 735 252 605 252Z'],[2519,'M617 -432C947 -432 1155 -286 1155 58V1056H813V908H812C746 1019 643 1079 506 1079C238 1079 52 853 52 539C52 229 232 7 509 7C647 7 756 62 812 187H813V24C813 -116 745 -188 617 -188C518 -188 451 -148 433 -82H104C136 -285 292 -432 617 -432ZM605 277C479 277 401 377 401 545C401 712 479 812 605 812C735 812 824 707 824 545C824 382 735 277 605 277Z'],[3770,'M596 -24C863 -24 1076 125 1115 338H806C781 268 709 224 608 224C472 224 392 309 388 443H1123V536C1123 856 904 1080 587 1080C274 1080 52 850 52 528C52 206 272 -24 596 -24ZM390 649C405 760 480 826 596 826C711 826 787 760 802 649Z'],[5350,'M608 -24C939 -24 1163 193 1163 528C1163 861 939 1080 608 1080C277 1080 52 861 52 528C52 193 277 -24 608 -24ZM608 250C487 250 401 349 401 528C401 706 488 806 608 806C728 806 815 706 815 528C815 349 728 250 608 250Z'],[6565,'M773 1056H556V1113C556 1193 586 1224 668 1224H773V1490H581C330 1490 211 1388 211 1173V1056H19V790H211V0H556V790H773Z'],[7787,'M402 0H801L991 753C1007 816 1022 889 1040 976C1058 889 1073 816 1089 753L1280 0H1678L2076 1490H1688L1540 828C1512 697 1486 567 1462 436C1436 567 1408 697 1378 828L1219 1490H862L703 828C672 696 644 565 618 434C594 565 568 696 540 828L392 1490H5Z'],[9868,'M440 574C440 718 510 785 619 785C728 785 791 717 791 592V0H1135V664C1135 924 1001 1079 772 1079C617 1079 511 1009 440 893V1490H96V0H440Z'],[11057,'M129 -418H360C537 -418 638 -340 710 -149L1165 1056H809L650 570C627 497 605 423 585 349C564 423 543 497 520 570L364 1056H4L410 2L392 -46C367 -123 347 -151 275 -151H129Z']];
const title=(cx,base,cap)=>{const s=cap/1490,x0=cx-12227*s/2;
  return GLYPHS.map(([x,d],i)=>`<g transform="translate(${(x0+x*s).toFixed(1)} ${base}) scale(${s.toFixed(5)} ${(-s).toFixed(5)})"><path d="${d}" fill="${i>5?LE:P}"/></g>`).join('');};

// The cast stands on the lit edge of a huge planet. Everything that matters stays
// in the middle 1544 x 422 px, the part YouTube shows on every device.
const CX=1280,EDGE=884,BIG=9000;
const edgeY=x=>EDGE+BIG-Math.sqrt(BIG*BIG-(x-CX)**2);
const POSES={reggie:['happy','wave'],stella:['amazed','shrugUp'],bo:['thinking','chin'],ollie:['excited','armsUp'],tess:['confused','shrug'],kiki:['happy','wave']};
const ORDER=['reggie','stella','bo','ollie','tess','kiki'];
const person=(id,x,s)=>{const [expression,pose]=POSES[id];
  const inner=renderMember(CAST.find(m=>m.id===id),{expression,pose,shadow:false}).replace(/^<svg[^>]*>/,'').replace(/<\/svg>$/,'');
  const y=edgeY(x)+3,a=Math.asin((x-CX)/BIG)*180/Math.PI;
  return `<g transform="translate(${x} ${y.toFixed(1)}) rotate(${a.toFixed(2)}) scale(${s}) translate(-100 -289)">${inner}</g>`;};
let seed=7;const rnd=()=>(seed=(seed*16807)%2147483647)/2147483647;
const stars=()=>{let o='';for(let i=0;i<150;i++){const x=rnd()*2560,y=rnd()*860,r=1.5+rnd()*3;
  if(Math.abs(x-CX)<800&&y>490)continue; if(Math.hypot(x-2235,y-640)<190)continue;
  o+=circ(x.toFixed(0),y.toFixed(0),r.toFixed(1),i%9?P:LE,`opacity="${(.35+rnd()*.5).toFixed(2)}"`);}return o;};
const banner=doc(2560,1440,`<rect width="2560" height="1440" fill="${SKY}"/>`+stars()+
  // atmosphere: two flat glow bands, so the cast's dark limbs stand out
  circ(CX,EDGE+BIG,BIG+236,mix(SKY,V,.3))+circ(CX,EDGE+BIG,BIG+112,mix(SKY,V,.62))+
  `<g transform="translate(2235 640) scale(.38) translate(-400 -400)">${mark('m',{dark:mix(DV,D,.62)})}</g>`+
  circ(CX,EDGE+BIG,BIG,LE)+circ(CX,EDGE+BIG+14,BIG,V)+circ(CX-60,EDGE+BIG+120,BIG,mix(V,DV,.45))+circ(CX-120,EDGE+BIG+290,BIG,mix(V,DV,.8))+
  title(CX,662,104)+ORDER.map((id,i)=>person(id,CX+(i-2.5)*212,.6)).join(''));

export const FILES={'profile-picture':profile,'video-watermark':water,'banner':banner};
if(process.argv[2])for(const [k,v] of Object.entries(FILES))fs.writeFileSync(`${process.argv[2]}/${k}.svg`,v);
