// lib2.js (reel_05+): parallax, light-wipe transition, portal, doors, room, mountains, dragon, pit hands
function lightWipe(t,at,dur=.55,col='255,235,200'){const k=(t-at)/dur;if(k<0||k>1)return;const x=lerp(-400,W+400,ease(k));g.save();
 const lg=g.createLinearGradient(x-380,0,x+380,0);lg.addColorStop(0,`rgba(${col},0)`);lg.addColorStop(.5,`rgba(${col},.95)`);lg.addColorStop(1,`rgba(${col},0)`);
 g.fillStyle=lg;g.translate(W/2,H/2);g.rotate(-.18);g.translate(-W/2,-H/2);g.fillRect(-400,-300,W+800,H+600);g.restore()}
// parallax skyline: depth 0..1 (far..near); pan in px
function paraCity(pan,a=1,y=BY,bright=0){[[0.25,'#121218',11,.55],[0.55,'#1c1c24',23,.75],[0.9,'#2a2a34',37,1]].forEach(([d,col,seed,al])=>{
 g.save();g.globalAlpha=a*al;g.translate(-((pan*d)%300)-150,0);let x=-20,i=0;while(x<W+600){const w=70+rnd(seed*50+i)*110,h=(150+rnd(seed*90+i)*420)*(1.25-d*.5);
  g.fillStyle='#07070a';g.fillRect(x,y-h,w,h);g.strokeStyle=col;g.lineWidth=2;g.strokeRect(x,y-h,w,h);
  for(let r=0;r<h/42-1;r++)for(let q=0;q<w/28-1;q++){if(rnd(i*31+r*7+q*3+seed)>.74-bright*.25){g.fillStyle=`rgba(255,210,120,${.18+.35*bright*d})`;g.fillRect(x+10+q*28,y-h+16+r*42,10,16)}}
  x+=w+8;i++}g.restore()})}
function portal(x,y,r,t,a=1,col='120,180,255'){if(a<=0)return;g.save();g.globalAlpha=a;
 for(let j=0;j<7;j++){const rr=r*(1-j*.12);g.strokeStyle=`rgba(${col},${.9-j*.11})`;g.lineWidth=6-j*.6;g.shadowColor=`rgb(${col})`;g.shadowBlur=30;
  g.beginPath();g.ellipse(x,y,rr,rr*.98,t*(j%2?1.4:-1.1)+j,0,Math.PI*1.6);g.stroke()}
 const rg=g.createRadialGradient(x,y,0,x,y,r);rg.addColorStop(0,'rgba(255,255,255,.9)');rg.addColorStop(.25,`rgba(${col},.35)`);rg.addColorStop(1,'rgba(0,0,0,0)');g.fillStyle=rg;g.beginPath();g.arc(x,y,r,0,7);g.fill();
 g.restore()}
function streaks(t,a=1,cx=W/2,cy=900,col='170,200,255'){g.save();for(let i=0;i<90;i++){const an=rnd(i)*7;const ph=(t*1.6+rnd(i+3))%1;const r1=40+ph*ph*1100,r2=r1+40+ph*260;
 g.globalAlpha=a*ph;g.strokeStyle=`rgb(${col})`;g.lineWidth=1+ph*3;g.beginPath();g.moveTo(cx+Math.cos(an)*r1,cy+Math.sin(an)*r1);g.lineTo(cx+Math.cos(an)*r2,cy+Math.sin(an)*r2);g.stroke()}g.restore()}
function bigDoor(x,w,h,open,a=1,{col='#fff',light='255,225,150',lightA=1}={}){const dx=x-w/2,dy=BY-h;g.save();g.globalAlpha*=a;stroke(col,6,18);g.strokeRect(dx,dy,w,h);
 if(open>0){const lg=g.createLinearGradient(0,dy,0,dy+h);lg.addColorStop(0,`rgba(${light},${.55*lightA})`);lg.addColorStop(1,`rgba(${light},${.12*lightA})`);g.fillStyle=lg;g.fillRect(dx,dy,w*open,h)}
 g.fillStyle='#0a0a0a';g.lineWidth=5;const pw=w*(1-open)*0.98+2;g.fillRect(dx+w-pw,dy,pw,h);g.strokeRect(dx+w-pw,dy,pw,h);
 g.beginPath();g.arc(dx+w-pw+18,dy+h*.55,7,0,7);g.fillStyle=col;g.fill();g.restore()}
function couch(x,a=1){g.save();g.globalAlpha*=a;stroke('#888',5,8);rrect(x-170,BY-120,340,90,18);g.stroke();rrect(x-200,BY-170,50,150,16);g.stroke();rrect(x+150,BY-170,50,150,16);g.stroke();
 g.beginPath();g.moveTo(x-160,BY-30);g.lineTo(x-160,BY);g.moveTo(x+160,BY-30);g.lineTo(x+160,BY);g.stroke();g.restore()}
function phoneGlow(x,y,a=1){g.save();g.globalAlpha*=a;const pg=g.createRadialGradient(x,y,2,x,y,160);pg.addColorStop(0,'rgba(120,170,255,.55)');pg.addColorStop(1,'rgba(120,170,255,0)');g.fillStyle=pg;g.fillRect(x-170,y-170,340,340);
 g.fillStyle='#bcd4ff';g.shadowColor='#8fb4ff';g.shadowBlur=20;rrect(x-11,y-18,22,36,4);g.fill();g.restore()}
function web(x,y,s,a=.5){g.save();g.globalAlpha*=a;stroke('#777',1.5,0);for(let j=0;j<6;j++){const an=Math.PI/2*j/5;g.beginPath();g.moveTo(x,y);g.lineTo(x+Math.cos(an)*s,y+Math.sin(an)*s);g.stroke()}
 for(let r=1;r<4;r++){g.beginPath();for(let j=0;j<6;j++){const an=Math.PI/2*j/5;const px=x+Math.cos(an)*s*r/4,py=y+Math.sin(an)*s*r/4;j?g.lineTo(px,py):g.moveTo(px,py)}g.stroke()}g.restore()}
function sun(x,y,r,a,t){if(a<=0)return;g.save();g.globalAlpha=a;const sg=g.createRadialGradient(x,y,r*.2,x,y,r*4);sg.addColorStop(0,'rgba(255,215,140,.75)');sg.addColorStop(.3,'rgba(255,160,80,.25)');sg.addColorStop(1,'rgba(255,120,60,0)');g.fillStyle=sg;g.fillRect(x-r*4,y-r*4,r*8,r*8);
 g.fillStyle=GOLD;g.shadowColor=GOLD;g.shadowBlur=60;g.beginPath();g.arc(x,y,r,0,7);g.fill();g.restore()}
function calendar(x,y,s,label,a=1,col='#fff'){g.save();g.globalAlpha*=a;g.translate(x,y);g.scale(s,s);stroke(col,6,20);rrect(-140,-130,280,260,24);g.stroke();g.beginPath();g.moveTo(-140,-60);g.lineTo(140,-60);g.stroke();
 g.beginPath();g.moveTo(-70,-155);g.lineTo(-70,-105);g.moveTo(70,-155);g.lineTo(70,-105);g.stroke();glowText(label,0,30,84,col);g.restore()}
