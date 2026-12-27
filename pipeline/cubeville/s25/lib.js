// Shared drawing library (reel_03+). Requires tl.js (const TL={cap,vo,starts,total}) loaded first.
const W=1080,H=1920,c=document.getElementById('c'),g=c.getContext('2d');
const RED='#ff3b2f',GOLD='#ffd27a';
const ease=t=>t<0?0:t>1?1:t<.5?2*t*t:1-Math.pow(-2*t+2,2)/2;
const eout=t=>t<0?0:t>1?1:1-Math.pow(1-t,3);
const cl=t=>Math.max(0,Math.min(1,t));
const lerp=(a,b,t)=>a+(b-a)*t;
const rnd=i=>{const x=Math.sin(i*127.1+311.7)*43758.5453;return x-Math.floor(x)};
const BY=1330, ST=TL.starts, TOTAL=TL.total, CAP=TL.cap, VO=TL.vo, VOFF=0.1;

// ---------- poses (feet at 0) ----------
const P={
 stand:{h:[0,-172],n:[0,-150],hip:[0,-82],le:[-20,-116],re:[20,-116],lh:[-24,-80],rh:[24,-80],lk:[-11,-41],rk:[11,-41],lf:[-17,0],rf:[17,0]},
 sad:{h:[8,-160],n:[2,-140],hip:[0,-80],le:[-14,-108],re:[18,-108],lh:[-10,-76],rh:[20,-74],lk:[-9,-41],rk:[9,-41],lf:[-15,0],rf:[15,0]},
 win:{h:[0,-176],n:[0,-152],hip:[0,-84],le:[-30,-182],re:[30,-182],lh:[-38,-224],rh:[38,-224],lk:[-13,-41],rk:[13,-41],lf:[-22,0],rf:[22,0]},
 walkA:{h:[4,-172],n:[3,-150],hip:[0,-82],le:[-14,-116],re:[18,-118],lh:[-4,-84],rh:[30,-90],lk:[12,-42],rk:[-8,-42],lf:[26,0],rf:[-22,0]},
 sit:{h:[6,-128],n:[2,-106],hip:[-10,-50],le:[18,-74],re:[22,-72],lh:[34,-50],rh:[38,-48],lk:[30,-50],rk:[36,-48],lf:[30,0],rf:[38,0]},
 lie:{h:[-150,-22],n:[-128,-22],hip:[-60,-20],le:[-100,-40],re:[-96,-6],lh:[-70,-48],rh:[-66,-4],lk:[-20,-24],rk:[-20,-14],lf:[22,-22],rf:[24,-10]},
 point:{h:[0,-172],n:[0,-150],hip:[0,-82],le:[-20,-116],re:[40,-150],lh:[-24,-80],rh:[78,-176],lk:[-11,-41],rk:[11,-41],lf:[-17,0],rf:[17,0]},
 fists:{h:[0,-170],n:[0,-148],hip:[0,-82],le:[-36,-120],re:[36,-120],lh:[-30,-150],rh:[30,-150],lk:[-15,-41],rk:[15,-41],lf:[-26,0],rf:[26,0]},
 punch:{h:[10,-168],n:[6,-146],hip:[0,-82],le:[40,-140],re:[-26,-118],lh:[92,-148],rh:[-14,-142],lk:[18,-42],rk:[-16,-40],lf:[34,0],rf:[-26,0]},
 run:{h:[18,-166],n:[12,-144],hip:[0,-80],le:[-12,-112],re:[34,-118],lh:[-30,-92],rh:[52,-138],lk:[28,-50],rk:[-20,-32],lf:[24,-4],rf:[-44,-14]},
 read:{h:[0,-170],n:[0,-148],hip:[0,-82],le:[-26,-112],re:[26,-112],lh:[-12,-124],rh:[12,-124],lk:[-11,-41],rk:[11,-41],lf:[-17,0],rf:[17,0]},
 head:{h:[-4,-166],n:[0,-148],hip:[0,-82],le:[-30,-150],re:[30,-150],lh:[-12,-176],rh:[12,-176],lk:[-11,-41],rk:[11,-41],lf:[-17,0],rf:[17,0]}
};
function mix(a,b,t){const o={};for(const k in a)o[k]=[lerp(a[k][0],b[k][0],t),lerp(a[k][1],b[k][1],t)];return o}
function walk(ph,fast=0){const a=Math.sin(ph),o={};const A=P.walkA;for(const k in A)o[k]=A[k].slice();
 o.lf=[22*a,0];o.rf=[-22*a,0];o.lk=[10*a,-42];o.rk=[-10*a,-42];o.lh=[-16*a,-84];o.rh=[16*a+6,-86];o.h=[4,-172+Math.abs(a)*3];return o}
// mood: 'neutral','sad','angry','happy','calm'; face: -1 left,0 front,1 right
function fig(x,y,s,pose,{alpha=1,color='#fff',glow=28,lw=7,mood='neutral',face=0,blink=0,hood=false}={}){
 if(alpha<=0)return;
 g.save();g.globalAlpha*=alpha;g.translate(x,y);g.scale(s,s);
 g.strokeStyle=color;g.fillStyle=color;g.lineWidth=lw;g.lineCap='round';g.lineJoin='round';
 g.shadowColor=color;g.shadowBlur=glow;
 const p=pose,L=(...pts)=>{g.beginPath();g.moveTo(...p[pts[0]]);for(let i=1;i<pts.length;i++)g.lineTo(...p[pts[i]]);g.stroke()};
 for(let k=0;k<(glow?2:1);k++){
  L('n','hip');L('n','le','lh');L('n','re','rh');L('hip','lk','lf');L('hip','rk','rf');
  g.beginPath();g.arc(p.h[0],p.h[1],20,0,7);g.fill();
  // hands + feet
  for(const q of ['lh','rh']){g.beginPath();g.arc(p[q][0],p[q][1],5.5,0,7);g.fill()}
 }
 // shirt hint (collar V) + belt
 g.lineWidth=3;g.shadowBlur=6;g.globalAlpha*=.7;
 const nx=p.n[0],ny=p.n[1];g.beginPath();g.moveTo(nx-9,ny+2);g.lineTo(nx,ny+14);g.lineTo(nx+9,ny+2);g.stroke();
 const hx=p.hip[0],hy=p.hip[1];g.beginPath();g.moveTo(hx-12,hy-4);g.lineTo(hx+12,hy-4);g.stroke();
 g.globalAlpha/=.7;
 if(hood){g.lineWidth=5;g.beginPath();g.arc(p.h[0],p.h[1]+2,28,Math.PI*1.05,Math.PI*1.95);g.stroke()}
 // face (dark marks on the glowing head)
 g.shadowBlur=0;g.fillStyle='#050505';g.strokeStyle='#050505';g.lineWidth=2.6;
 const fx=p.h[0]+face*6,fy=p.h[1];
 const eh=blink?0.8:(mood==='angry'?2.2:3.2);
 g.beginPath();g.ellipse(fx-7,fy-3,2.6,eh,0,0,7);g.ellipse(fx+7,fy-3,2.6,eh,0,0,7);g.fill();
 g.beginPath();
 if(mood==='angry'){g.moveTo(fx-12,fy-11);g.lineTo(fx-3,fy-7);g.moveTo(fx+12,fy-11);g.lineTo(fx+3,fy-7);g.stroke();g.beginPath();g.moveTo(fx-6,fy+9);g.lineTo(fx+6,fy+9)}
 else if(mood==='sad'){g.arc(fx,fy+13,6,Math.PI*1.15,Math.PI*1.85)}
 else if(mood==='happy'){g.arc(fx,fy+4,7,Math.PI*.15,Math.PI*.85)}
 else if(mood==='calm'){g.moveTo(fx-5,fy+8);g.quadraticCurveTo(fx,fy+11,fx+5,fy+8)}
 else{g.moveTo(fx-5,fy+9);g.lineTo(fx+5,fy+9)}
 g.stroke();
 g.restore();
}
// ---------- environment ----------
function bg(tint='#0d0d0f'){g.fillStyle='#000';g.fillRect(0,0,W,H);const v=g.createRadialGradient(W/2,H*.55,200,W/2,H*.55,1150);v.addColorStop(0,tint);v.addColorStop(1,'#000');g.fillStyle=v;g.fillRect(0,0,W,H)}
function stars(t,a=1,n=140,speed=0,par=0){g.save();for(let i=0;i<n;i++){const z=.3+rnd(i)*0.7;let x=(rnd(i+7)*W+par*z)%W;if(x<0)x+=W;const y=(rnd(i+3)*H*0.75+t*speed*z)%(H*0.75);
 g.globalAlpha=a*(0.25+0.6*z)*(0.7+0.3*Math.sin(t*2+i));g.fillStyle='#fff';g.beginPath();g.arc(x,y,1+z*2.2,0,7);g.fill()}g.restore()}
function dust(t,a=1){g.save();for(let i=0;i<40;i++){const sx=(i*197.3)%W,sy=(i*331.7+t*12*(1+i%3))%H;g.globalAlpha=a*(.05+.05*Math.sin(t*1.3+i));g.fillStyle='#fff';g.beginPath();g.arc(sx,H-sy,2+i%3,0,7);g.fill()}g.restore()}
function floor(a=1,y=BY){g.save();g.globalAlpha=.35*a;g.strokeStyle='#fff';g.lineWidth=2;g.setLineDash([6,10]);g.beginPath();g.moveTo(60,y);g.lineTo(1020,y);g.stroke();g.restore()}
function spot(x,y,a,w=340,col='255,255,255'){if(a<=0)return;g.save();g.globalAlpha=a;
 const gr=g.createLinearGradient(0,y-900,0,y);gr.addColorStop(0,`rgba(${col},0)`);gr.addColorStop(1,`rgba(${col},0.11)`);
 g.fillStyle=gr;g.beginPath();g.moveTo(x-60,y-900);g.lineTo(x+60,y-900);g.lineTo(x+w/2,y);g.lineTo(x-w/2,y);g.fill();
 const e=g.createRadialGradient(x,y,0,x,y,w/2);e.addColorStop(0,`rgba(${col},.24)`);e.addColorStop(1,`rgba(${col},0)`);
 g.fillStyle=e;g.save();g.translate(x,y);g.scale(1,.18);g.beginPath();g.arc(0,0,w/2,0,7);g.fill();g.restore();g.restore()}
function glowText(s,x,y,size,col='#fff',a=1,font='Mont',w=900){g.save();g.globalAlpha*=a;g.font=w+' '+size+'px '+font;g.textAlign='center';g.textBaseline='middle';g.fillStyle=col;g.shadowColor=col;g.shadowBlur=24;g.fillText(s,x,y);g.restore()}
function stroke(col='#fff',w=5,blur=14){g.strokeStyle=col;g.lineWidth=w;g.shadowColor=col;g.shadowBlur=blur;g.lineCap='round';g.lineJoin='round'}
function line(x1,y1,x2,y2,col='#fff',w=5,a=1,blur=16){g.save();g.globalAlpha*=a;stroke(col,w,blur);g.beginPath();g.moveTo(x1,y1);g.lineTo(x2,y2);g.stroke();g.restore()}
function rrect(x,y,w,h,r){g.beginPath();g.moveTo(x+r,y);g.arcTo(x+w,y,x+w,y+h,r);g.arcTo(x+w,y+h,x,y+h,r);g.arcTo(x,y+h,x,y,r);g.arcTo(x,y,x+w,y,r);g.closePath()}
function rays(x,y,a,t,col='#fff',r1=200){if(a<=0)return;g.save();g.globalAlpha=a;stroke(col,4,20);
 for(let i=0;i<14;i++){const an=i/14*Math.PI*2+t*.2;const r2=r1+50+20*Math.sin(t*3+i);g.beginPath();g.moveTo(x+Math.cos(an)*r1,y+Math.sin(an)*r1);g.lineTo(x+Math.cos(an)*r2,y+Math.sin(an)*r2);g.stroke()}g.restore()}
function skyline(a=1,y=BY,seed=1,col='#2a2a30'){g.save();g.globalAlpha=a;let x=-20,i=0;while(x<W+40){const w=60+rnd(seed*50+i)*90,h=120+rnd(seed*90+i)*360;
 g.fillStyle='#08080a';g.fillRect(x,y-h,w,h);stroke(col,2,0);g.strokeRect(x,y-h,w,h);
 for(let r=0;r<h/40-1;r++)for(let q=0;q<w/26-1;q++){if(rnd(i*31+r*7+q*3+seed)>.78){g.fillStyle='rgba(255,210,120,.35)';g.fillRect(x+10+q*26,y-h+16+r*40,10,16)}}
 x+=w+6;i++}g.restore()}
function rain(t,a=1,n=90,col='rgba(200,210,255,.35)'){g.save();g.globalAlpha=a;g.strokeStyle=col;g.lineWidth=2;for(let i=0;i<n;i++){const x=(rnd(i)*W*1.2+t*-120)%W,y=(rnd(i+5)*H+t*1400*(.8+rnd(i+9)*.4))%H;
 g.beginPath();g.moveTo((x+W)%W,y);g.lineTo((x+W)%W-6,y+38);g.stroke()}g.restore()}
function flash(t,at,dur=.35,a=.85,col='255,255,255'){const k=(t-at)/dur;if(k<0||k>1)return;g.save();g.globalAlpha=a*(1-k)*(1-k);g.fillStyle=`rgb(${col})`;g.fillRect(0,0,W,H);g.restore()}
function sparks(x,y,t0,t,n=30,col=GOLD,spd=600){const k=t-t0;if(k<0||k>1.4)return;g.save();for(let i=0;i<n;i++){const an=rnd(i+t0)*Math.PI*2,sp=spd*(.4+rnd(i*3+t0)*.8);
 const px=x+Math.cos(an)*sp*k,py=y+Math.sin(an)*sp*k+400*k*k;g.globalAlpha=cl(1-k/1.4);g.fillStyle=col;g.shadowColor=col;g.shadowBlur=12;g.beginPath();g.arc(px,py,3+rnd(i)*3,0,7);g.fill()}g.restore()}
function ring(x,y,k,a,col='#fff'){if(k<0||k>1)return;g.save();g.globalAlpha=a*(1-k);stroke(col,4,14);g.beginPath();g.arc(x,y,20+k*110,0,7);g.stroke();g.restore()}
// camera: call cam(zoom,cx,cy,shake) before scene; restore with g.restore()
function cam(z,cx,cy,shake=0,t=0){g.save();const sx=shake*(rnd(Math.floor(t*30))-.5)*2,sy=shake*(rnd(Math.floor(t*30)+99)-.5)*2;g.translate(cx+sx,cy+sy);g.scale(z,z);g.translate(-cx,-cy)}

// ---------- captions ----------
function wrapWords(words,font,maxW){g.font=font;const lines=[[]];let w=0;const sp=g.measureText(' ').width;
 for(const wd of words){const ww=g.measureText(wd).width;if(lines.at(-1).length&&w+sp+ww>maxW){lines.push([]);w=0}w+=(lines.at(-1).length?sp:0)+ww;lines.at(-1).push(wd)}return lines}
let CAPY=560;
function captions(t){
 for(let ci=0;ci<CAP.length;ci++){const [s,e,en,ar,red]=CAP[ci];
  if(t<s||t>e+.35)continue;
  const out=t>e?1-cl((t-e)/.35):1;
  const words=en.split(' ');const vi=ST.indexOf(s);const vd=(VO[vi]||((e-s)*0.72))*0.92;
  const lens=words.map(w=>w.replace(/[^A-Za-z0-9']/g,'').length+1.5);const tot=lens.reduce((a,b)=>a+b,0);const starts=[];{let acc=0;for(const L of lens){starts.push(s+VOFF+acc/tot*vd);acc+=L}}
  const font='900 84px Mont, Arial';const lines=wrapWords(words,font,900);
  const lh=112;let y0=CAPY-(lines.length-1)*lh/2;let idx=0;
  g.save();g.globalAlpha=out;g.textBaseline='middle';g.font=font;const sp=g.measureText(' ').width;
  // soft dark plate for readability
  {const pg=g.createRadialGradient(W/2,y0+lines.length*lh/2,50,W/2,y0+lines.length*lh/2,620);pg.addColorStop(0,'rgba(0,0,0,.55)');pg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=pg;g.fillRect(0,y0-160,W,lines.length*lh+300)}
  lines.forEach((ln,li)=>{
   const total=ln.reduce((a,w)=>a+g.measureText(w).width,0)+sp*(ln.length-1);
   let x=W/2-total/2;const y=y0+li*lh;
   for(const wd of ln){const ws=starts[idx]-0.06;const k=cl((t-ws)/.18);const ww=g.measureText(wd).width;
    if(k>0){const sc=lerp(1.18,1,ease(k));const isR=red.includes(wd);
     g.save();g.globalAlpha=out*k;g.translate(x+ww/2,y);g.scale(sc,sc);
     g.fillStyle=isR?RED:'#fff';g.shadowColor=isR?RED:'rgba(255,255,255,.6)';g.shadowBlur=isR?34:16;
     g.textAlign='center';g.fillText(wd,0,0);g.restore()}
    x+=ww+sp;idx++}
  });
  const aw=ar.split(' ');let ay=y0+lines.length*lh+34;
  g.font='800 58px CairoAR, Arial';g.direction='rtl';const asp=g.measureText(' ').width;
  const alines=[[]];{let w=0;aw.forEach((wd,i)=>{const ww=g.measureText(wd).width;if(w+ww>900&&alines[alines.length-1].length){alines.push([]);w=0}alines[alines.length-1].push(i);w+=ww+asp})}
  alines.forEach((ln,li)=>{const tot=ln.reduce((a,i)=>a+g.measureText(aw[i]).width,0)+asp*(ln.length-1);let ax=W/2+tot/2;const yy=ay+li*74;
   ln.forEach(i=>{const wd=aw[i];const ws=s+(i/aw.length)*vd+.08;const k=cl((t-ws)/.25);const ww=g.measureText(wd).width;
    if(k>0){g.save();g.globalAlpha=out*k*.95;g.fillStyle='#f0f0f0';g.shadowColor='rgba(0,0,0,.9)';g.shadowBlur=10;g.textAlign='right';g.fillText(wd,ax,yy+(1-ease(k))*14);g.restore()}
    ax-=ww+asp})});
  g.restore();
 }
}
function cta(t,k){const a=cl(k/.4);g.save();g.globalAlpha=a;glowText('Follow if you needed this.',W/2,620,60,'#fff');g.restore();
 g.save();g.globalAlpha=a;g.direction='rtl';g.fillStyle='#ccc';g.font='800 52px CairoAR';g.textAlign='center';g.textBaseline='middle';g.fillText('تابِع إن كنتَ بحاجةٍ لسماع هذا.',W/2,720,940);g.restore();
 g.save();g.globalAlpha=a*.8;glowText('@stronger_u_ar',W/2,800,34,'#888');g.restore()}
function sceneIdx(t){let i=ST.length-1;while(i>0&&t<ST[i]-0.15)i--;return i}
function finish(t){const f=cl((TOTAL-.1-t)/.5);if(f<1){g.globalAlpha=1-f;g.fillStyle='#000';g.fillRect(0,0,W,H);g.globalAlpha=1}}
window.ready=Promise.all([document.fonts.load("900 84px Mont"),document.fonts.load("800 62px CairoAR","ع"),document.fonts.load("700 62px CairoAR","ع")]);
window.frame=(t)=>{render(t);return c.toDataURL('image/jpeg',0.9)};

// ONE-WORD caption style (test 2026-12-03): one big word at a time, thick black outline, key words yellow, Fusha line under it
function captions1(t, Y=1290){
 for(let ci=0;ci<CAP.length;ci++){const [s,e,en,ar,red]=CAP[ci]; if(t<s||t>e+.3)continue; if(CAP[ci+1]&&t>=CAP[ci+1][0])continue;
  const out=t>e?1-cl((t-e)/.3):1; const words=en.split(' '); const vi=ST.indexOf(s); const vd=(VO[vi]||((e-s)*.72))*.94;
  const lens=words.map(w=>w.replace(/[^A-Za-z0-9']/g,'').length+1.5); const tot=lens.reduce((a,b)=>a+b,0); const starts=[]; {let acc=0; for(const L of lens){starts.push(s+VOFF+acc/tot*vd); acc+=L}}
  let wi=0; for(let i=0;i<words.length;i++) if(t>=starts[i]-.04) wi=i;
  const wd=words[wi].replace(/["“”]/g,''), k=cl((t-starts[wi]+.04)/.12), sc=lerp(1.35,1,eout(k)), isK=red.includes(words[wi]);
  let size=150; g.font=`900 ${size}px Mont, Arial`; while(g.measureText(wd).width>960&&size>70){size-=6; g.font=`900 ${size}px Mont, Arial`}
  g.save(); g.globalAlpha=out; g.translate(W/2,Y); g.scale(sc,sc); g.rotate((rnd(wi+ci*31)-.5)*.06); g.textAlign='center'; g.textBaseline='middle'; g.lineJoin='round';
  g.lineWidth=size*.2; g.strokeStyle='#000'; g.shadowColor='rgba(0,0,0,.7)'; g.shadowBlur=20; g.shadowOffsetY=8; g.strokeText(wd,0,0); g.shadowColor='transparent';
  {const cw=wd.replace(/[^A-Za-z]/g,'').toLowerCase(); g.fillStyle=cw==='gardener'?'#6ae86a':cw==='green'?'#6ae86a':isK?'#ffd23a':'#ffffff';} g.fillText(wd,0,0); g.restore();
  g.save(); g.globalAlpha=out*.95; g.font='800 50px CairoAR, Arial'; g.direction='rtl'; g.textAlign='center'; g.textBaseline='middle'; g.lineJoin='round'; g.lineWidth=10; g.strokeStyle='rgba(0,0,0,.85)';
  const aw=ar.split(' '), alines=[[]]; {let w=0; for(const a of aw){const ww=g.measureText(a+' ').width; if(w+ww>920&&alines[alines.length-1].length){alines.push([]);w=0} alines[alines.length-1].push(a); w+=ww}}
  alines.forEach((ln,li)=>{const tx=ln.join(' '), yy=Y+130+li*66; g.strokeText(tx,W/2,yy); g.fillStyle='#f2f2f2'; g.fillText(tx,W/2,yy)}); g.restore();
 }
}
