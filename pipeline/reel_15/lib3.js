// lib3.js (reel_09+): profile head with face, red thought-lines, monster face, blade slash, fog, dead trees, masked figure
const HX=540,HY=1290; // head anchor
function headPath(s=1){g.beginPath();const p=(x,y)=>[HX+x*s,HY+y*s];
 g.moveTo(...p(-60,330));g.bezierCurveTo(...p(-70,250),...p(-230,220),...p(-250,40));g.bezierCurveTo(...p(-270,-160),...p(-140,-330),...p(40,-320));
 g.bezierCurveTo(...p(180,-310),...p(250,-200),...p(240,-70));g.lineTo(...p(250,-30));g.lineTo(...p(300,40));g.lineTo(...p(255,60));g.lineTo(...p(262,95));
 g.lineTo(...p(250,110));g.lineTo(...p(258,135));g.quadraticCurveTo(...p(240,190),...p(170,190));g.quadraticCurveTo(...p(150,240),...p(120,250));g.lineTo(...p(110,330))}
function head(s,a,{col='#e8eef7',glow=22,mood='neutral',eyeOpen=1,mouthOpen=0,taped=0}={}){if(a<=0)return;g.save();g.globalAlpha*=a;
 headPath(s);g.fillStyle='#050507';g.fill();stroke(col,6,glow);g.stroke();
 const p=(x,y)=>[HX+x*s,HY+y*s];
 // eye
 g.save();g.translate(...p(165,-60));g.scale(s,s);stroke(col,5,glow);g.beginPath();g.ellipse(0,0,34,18*eyeOpen+1,0,0,7);g.stroke();
 if(eyeOpen>.2){g.fillStyle=col;g.beginPath();g.arc(12,0,9,0,7);g.fill()}
 // brow
 g.beginPath();const bt=mood==='angry'?[-40,-34,30,-22]:mood==='sad'?[-40,-26,30,-40]:mood==='calm'?[-40,-34,30,-36]:[-40,-32,30,-32];g.moveTo(bt[0],bt[1]);g.lineTo(bt[2],bt[3]);g.stroke();g.restore();
 // lips
 g.save();g.translate(...p(232,150));g.scale(s,s);stroke(col,4,glow);g.beginPath();
 if(mood==='happy'||mood==='calm'){g.moveTo(-26,-4);g.quadraticCurveTo(-8,8,8,-2)}else{g.moveTo(-26,0);g.lineTo(6,0)}
 if(mouthOpen>0){g.moveTo(-24,0);g.quadraticCurveTo(-8,14*mouthOpen,6,0)}g.stroke();
 if(taped>0){g.globalAlpha*=taped;g.fillStyle='#d9d4c4';g.save();g.rotate(-.15);g.fillRect(-40,-14,62,26);g.restore();g.strokeStyle='#999';g.lineWidth=2;g.beginPath();g.moveTo(-30,-10);g.lineTo(-28,10);g.stroke()}
 g.restore();g.restore()}
// red thought lines: N random-walk strands growing with prog (0..1); cut (0..1) removes strands from the end of list
function thoughtLines(seed,n,prog,t,{cut=0,clip=true,s=1,col='255,40,40',fall=0}={}){g.save();if(clip){headPath(s);g.clip()}
 const keep=Math.floor(n*(1-cut));
 for(let j=0;j<n;j++){const len=Math.floor(60*cl(prog*1.6-j/n*.6));if(len<2)continue;const dead=j>=keep;let x=HX-40+(rnd(seed+j)-.5)*260,y=HY-90+(rnd(seed+j*3)-.5)*300;let an=rnd(seed+j*7)*7;
  g.strokeStyle=`rgba(${col},${dead?.25*(1-fall):.55+.35*rnd(j)})`;g.lineWidth=dead?1.5:2+rnd(j+1)*2.5;g.shadowColor=`rgb(${col})`;g.shadowBlur=dead?0:10;
  g.beginPath();g.moveTo(x,y+(dead?fall*600*rnd(j):0));for(let q=0;q<len;q++){an+=(rnd(seed*13+j*61+q)-.5)*1.6+Math.sin(t*1.5+j+q*.2)*.08;x+=Math.cos(an)*14;y+=Math.sin(an)*14;
   if(x<HX-300||x>HX+320)an+=Math.PI;if(y<HY-360||y>HY+250)an+=Math.PI;g.lineTo(x,y+(dead?fall*600*rnd(j):0))}g.stroke()}
 g.restore()}
function monsterFace(x,y,s,a,t,{talk=0,crack=0}={}){if(a<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s,s);
 const bk=g.createRadialGradient(0,10,20,0,10,190);bk.addColorStop(0,'rgba(0,0,0,.92)');bk.addColorStop(.7,'rgba(0,0,0,.75)');bk.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=bk;g.beginPath();g.ellipse(0,10,190,170,0,0,7);g.fill();
 // eyes
 for(const sd of[-1,1]){g.save();g.translate(sd*60,-20);g.fillStyle='#ff2a1f';g.shadowColor='#ff2a1f';g.shadowBlur=40;g.beginPath();g.moveTo(-34*sd,8);g.quadraticCurveTo(0,-26,34*sd,-14);g.quadraticCurveTo(6*sd,18,-34*sd,8);g.fill();
  g.fillStyle='#000';g.shadowBlur=0;g.beginPath();g.ellipse(4*sd,-3,5,11,0,0,7);g.fill();g.restore();
  stroke('#ff4a3a',7,20);g.beginPath();g.moveTo(sd*18,-38);g.lineTo(sd*100,-70);g.stroke()}
 // mouth with teeth
 const mo=10+40*talk;stroke('#ff4a3a',5,20);g.fillStyle='#0a0000';g.beginPath();g.moveTo(-80,70);g.quadraticCurveTo(0,70-mo*.3,80,70);g.quadraticCurveTo(0,90+mo,-80,70);g.fill();g.stroke();
 g.fillStyle='#f2e8e0';g.shadowColor='#fff';g.shadowBlur=6;for(let i=0;i<7;i++){const tx=-66+i*22;g.beginPath();g.moveTo(tx,72-mo*.05);g.lineTo(tx+10,72+12+mo*.15);g.lineTo(tx+20,72-mo*.05);g.fill();g.beginPath();g.moveTo(tx+4,88+mo*.95);g.lineTo(tx+14,76+mo*.6);g.lineTo(tx+22,88+mo*.95);g.fill()}
 if(crack>0){stroke('#ffd27a',4,18);g.globalAlpha=a*crack;g.beginPath();g.moveTo(-10,-110);g.lineTo(10,-50);g.lineTo(-14,0);g.lineTo(12,60);g.lineTo(-6,130);g.stroke()}
 g.restore()}
function slash(x1,y1,x2,y2,k,a=1){if(k<=0||k>1.6)return;const e=cl(k/.25),fade=1-cl((k-.4)/1.2);g.save();g.globalAlpha=a*fade;g.strokeStyle='#fff6d8';g.shadowColor=GOLD;g.shadowBlur=40;g.lineWidth=10*(1-cl(k-.2));
 g.beginPath();g.moveTo(x1,y1);g.lineTo(lerp(x1,x2,e),lerp(y1,y2,e));g.stroke();g.restore()}
// fog
function fog(t,a=1,y0=900,layers=4,speed=1){g.save();for(let l=0;l<layers;l++){const off=((t*20*speed*(l+1))%(W*2));for(let j=0;j<6;j++){const x=((j*400-off)%(W+800)+W+800)%(W+800)-400,y=y0+l*170+Math.sin(t*.3+j+l)*30;
 const fg=g.createRadialGradient(x,y,10,x,y,420);fg.addColorStop(0,`rgba(190,196,205,${.10*a})`);fg.addColorStop(1,'rgba(190,196,205,0)');g.fillStyle=fg;g.fillRect(x-420,y-420,840,840)}}g.restore()}
function fogWall(a){g.save();const lg=g.createLinearGradient(0,600,0,H);lg.addColorStop(0,`rgba(150,156,166,${.0*a})`);lg.addColorStop(.45,`rgba(150,156,166,${.22*a})`);lg.addColorStop(1,`rgba(120,126,136,${.35*a})`);g.fillStyle=lg;g.fillRect(0,0,W,H);g.restore()}
function deadTree(x,y,s,a,seed){g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s,s);g.strokeStyle='#1d1f24';g.lineCap='round';
 const br=(len,an,w,d)=>{if(d>5)return;g.lineWidth=w;g.beginPath();g.moveTo(0,0);g.lineTo(0,-len);g.stroke();g.save();g.translate(0,-len);
  for(const sd of[-1,1]){if(rnd(seed+d*7+sd)>.25){g.save();g.rotate(sd*(.3+rnd(seed+d+sd*3)*.5));br(len*.7,0,w*.65,d+1);g.restore()}}g.restore()};br(160,0,14,0);g.restore()}
function maskFigure(x,y,s,a,t,{reveal=1}={}){if(a<=0)return;g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s,s);
 // dark coat silhouette
 g.fillStyle='#08080a';g.beginPath();g.moveTo(-70,0);g.lineTo(-90,-200);g.quadraticCurveTo(-80,-300,-40,-320);g.lineTo(40,-320);g.quadraticCurveTo(80,-300,90,-200);g.lineTo(70,0);g.closePath();g.fill();
 g.strokeStyle='rgba(200,200,210,.35)';g.lineWidth=3;g.stroke();
 // hood
 g.beginPath();g.ellipse(0,-372,64,78,0,0,7);g.fillStyle='#060607';g.fill();g.stroke();
 // mask
 g.save();g.globalAlpha*=reveal;g.fillStyle='#e9e6df';g.shadowColor='#fff';g.shadowBlur=24;g.beginPath();g.ellipse(0,-368,40,54,0,0,7);g.fill();
 g.fillStyle='#000';g.shadowBlur=0;for(const sd of[-1,1]){g.beginPath();g.ellipse(sd*15,-380,9,6,sd*.3,0,7);g.fill()}
 g.strokeStyle='#999';g.lineWidth=2;g.beginPath();g.moveTo(-12,-340);g.quadraticCurveTo(0,-334,12,-340);g.stroke();
 g.strokeStyle='#555';g.beginPath();g.moveTo(8,-420);g.lineTo(2,-392);g.lineTo(10,-372);g.stroke();
 g.fillStyle='rgba(255,40,40,.9)';g.shadowColor='#f00';g.shadowBlur=20;for(const sd of[-1,1]){g.beginPath();g.arc(sd*15,-380,2.5+Math.sin(t*4)*.5,0,7);g.fill()}
 g.restore();g.restore()}

// ---- v2 (2026-12-01): professional flowing thought-lines (replaces the scribbles) ----
// smooth contour lines orbiting the mind, layered glow, additive blending; chaos grows with prog
function thoughtLines(seed,n,prog,t,{cut=0,clip=true,s=1,fall=0}={}){
 const cx=HX-10*s,cy=HY-70*s,N=clip?Math.max(20,Math.round(n*1.2)):Math.round(n*.8);
 const chaos=.25+.9*cl(prog);g.save();if(clip){headPath(s);g.clip()}g.globalCompositeOperation='lighter';g.lineCap='round';
 const keep=Math.floor(N*(1-cut));
 for(let i=0;i<N;i++){const vis=prog*1.25-(i/N);if(vis<=0)continue;const dead=i>=keep;
  const r0=(clip?18+i*(280/N):270+i*(150/N))*s;const a0=rnd(seed+i*3)*Math.PI*2;const span=Math.min(1,vis*2.4)*(clip?Math.PI*2*(.55+.45*rnd(seed+i)):Math.PI*(.5+rnd(i)));
  const ph=rnd(seed+i*7)*6,dir=i%2?1:-1,sp=.25+rnd(i+9)*.35;
  const pts=[];for(let q=0;q<=72;q++){const th=a0+dir*span*q/72+dir*t*sp;
   const r=r0*(1+chaos*(.16*Math.sin(3*th+ph+t*.7)+.08*Math.sin(7*th-ph*1.3-t*1.1))+chaos*.05*Math.sin(11*th+t*2+i));
   pts.push([cx+Math.cos(th)*r*1.02,cy+Math.sin(th)*r*1.18+(dead?fall*fall*900*(.5+rnd(i)):0)])}
  const hue=i%4===0?'255,120,90':i%3===0?'255,70,60':'255,40,45';const al=(dead?.35*(1-fall):1)*(clip?1:.6);
  for(const [lw,a] of [[7*s,.05],[3*s,.12],[1.3*s,.75]]){g.strokeStyle=`rgba(${hue},${a*al})`;g.lineWidth=lw;g.beginPath();g.moveTo(...pts[0]);
   for(let q=1;q<pts.length-1;q++){const mx=(pts[q][0]+pts[q+1][0])/2,my=(pts[q][1]+pts[q+1][1])/2;g.quadraticCurveTo(pts[q][0],pts[q][1],mx,my)}g.stroke()}
  // travelling spark on a few lines
  if(!dead&&i%6===0){const q=Math.floor(((t*.5+rnd(i))%1)*(pts.length-1));g.fillStyle='rgba(255,220,200,.9)';g.beginPath();g.arc(pts[q][0],pts[q][1],2.6*s,0,7);g.fill()}
 }
 g.restore()}
