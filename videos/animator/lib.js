let g=document.getElementById('c').getContext('2d');
const C=g.canvas,W=1080,H=1920,TAU=Math.PI*2;
// ---------- helpers ----------
const clamp=(x,a=0,b=1)=>Math.min(b,Math.max(a,x)),lerp=(a,b,t)=>a+(b-a)*t;
const ease=(t,a,b)=>{t=clamp((t-a)/(b-a));return t*t*(3-2*t)};
const rnd=i=>{const x=Math.sin(i*127.1+11.7)*43758.5453;return x-Math.floor(x)};
const P=d=>new Path2D(d);
function at(x,y,s,r,f){g.save();g.translate(x,y);if(r)g.rotate(r);if(s!==1)Array.isArray(s)?g.scale(...s):g.scale(s,s);f();g.restore()}
function ell(x,y,a,b,r=0){const p=new Path2D();p.ellipse(x,y,a,b,r,0,TAU);return p}
function fill(p,c){g.fillStyle=c;g.fill(p)}
function line(p,c,w){g.strokeStyle=c;g.lineWidth=w;g.lineCap=g.lineJoin='round';g.stroke(p)}
// flat shape lit from one side: thin rim of light plus a soft shadow side
function lit(p,c,rim,dx=-6,dy=4,shade){g.save();g.clip(p);fill(p,rim);g.translate(dx,dy);fill(p,c);
  if(shade){g.translate(dx*5,dy*5);g.globalCompositeOperation='source-over';g.beginPath();g.rect(-3000,-3000,6000,6000);g.save();g.restore();g.globalAlpha=.55;
    const q=new Path2D();q.rect(-3000,-3000,6000,6000);q.addPath(p);g.fillStyle=shade;g.fill(q,'evenodd')}g.restore()}
function sky(stops){const d=g.createLinearGradient(0,0,0,1330);stops.forEach(([o,c])=>d.addColorStop(o,c));g.fillStyle=d;g.fillRect(-200,-200,W+400,H+400)}
function glow(x,y,r,c,a=1){if(r<=0)return;const d=g.createRadialGradient(x,y,0,x,y,r);d.addColorStop(0,c);d.addColorStop(1,c.slice(0,7)+'00');g.save();g.globalAlpha*=a;g.fillStyle=d;g.fillRect(x-r,y-r,2*r,2*r);g.restore()}
// ---------- scenery ----------
function moon(x,y,r,c,c2,gl){glow(x,y,r*3,gl,.55);glow(x,y,r*1.6,gl,.6);fill(ell(x,y,r,r),c);g.save();g.clip(ell(x,y,r,r));
  [[-.35,-.3,.22],[.3,.1,.3],[-.2,.45,.16],[.42,-.45,.12],[-.62,.15,.1],[.05,-.65,.09]].forEach(([a,b,s])=>fill(ell(x+a*r,y+b*r,s*r,s*r*.92),c2));g.restore()}
function stars(t,n,yMax,c){for(let i=0;i<n;i++){g.globalAlpha=.25+.6*Math.abs(Math.sin(t*1.3+i*2.1));fill(ell(rnd(i)*W,rnd(i+99)*yMax,1.5+rnd(i+7)*2.5,1.5+rnd(i+7)*2.5),c)}g.globalAlpha=1}
function cloud(x,y,s,c){const p=new Path2D();[[-230,10,120,34],[-90,-22,140,58],[70,-36,120,62],[210,4,140,38],[0,20,320,30]].forEach(e=>p.addPath(ell(x+e[0]*s,y+e[1]*s,e[2]*s,e[3]*s)));fill(p,c)}
function palm(x,y,h,lean,c,sw,rim){const tx=x+lean,ty=y-h;line(P(`M${x},${y} Q${x+lean*.15},${y-h*.55} ${tx},${ty}`),c,h*.032);
  if(rim)line(P(`M${x+h*.012},${y} Q${x+lean*.15+h*.012},${y-h*.55} ${tx+h*.01},${ty}`),rim,3);
  for(let i=0;i<8;i++){const a=-Math.PI*(.06+i*.125)+Math.sin(sw+i)*.045,L=h*(.34+.06*rnd(i)),ex=tx+Math.cos(a)*L,ey=ty+Math.sin(a)*L*.6+L*.36,mx=tx+Math.cos(a)*L*.55,my=ty+Math.sin(a)*L*.85-L*.05;
    fill(P(`M${tx},${ty} Q${mx},${my-L*.12} ${ex},${ey} Q${mx},${my+L*.14} ${tx},${ty+4}Z`),c)}
  fill(ell(tx-9,ty+10,9,11),c);fill(ell(tx+9,ty+12,9,11),c)}
function jungle(y,amp,seed,c,step=70){let d=`M-200,${H} L-200,${y}`;for(let x=-200;x<W+260;x+=step){const h=amp*(.35+rnd(seed+x)*.9);d+=` Q${x+step*.1},${y-h} ${x+step*.5},${y-h*.95} Q${x+step*.95},${y-h*.9} ${x+step},${y-amp*.2}`}fill(P(d+` L${W+300},${H}Z`),c)}
function reeds(y,n,seed,c,rim,t,hmax){for(let i=0;i<n;i++){const x=rnd(seed+i)*(W+80)-40,h=hmax*(.4+.6*rnd(seed+i+50)),s=Math.sin(t*1.4+i*1.7)*h*.07+(rnd(i+seed*3)-.5)*h*.55;
  fill(P(`M${x-7},${y} Q${x-2},${y-h*.6} ${x+s},${y-h} Q${x+9},${y-h*.5} ${x+8},${y}Z`),i%4==0?rim:c)}}
function flies(t,n,c,y0,y1){for(let i=0;i<n;i++){const x=(rnd(i+3)*W+Math.sin(t*.7+i)*50),y=lerp(y0,y1,rnd(i+31))+Math.cos(t*.9+i*2)*30,a=Math.max(0,Math.sin(t*2+i*2.4));glow(x,y,26,c,a*.7);g.globalAlpha=a;fill(ell(x,y,4,4),'#fff6c8');g.globalAlpha=1}}
function water(t,y,c,hi){fill(P(`M-200,${y}H${W+200}V${H+200}H-200Z`),c);for(let i=0;i<46;i++){const yy=y+14+Math.pow(rnd(i+5),1.4)*(H-y),w=40+rnd(i+12)*210*(yy-y+90)/500,x=rnd(i+60)*W+Math.sin(t*.8+i)*18;g.globalAlpha=.1+.28*rnd(i+22);fill(ell(x,yy,w,2.6),hi)}g.globalAlpha=1}
function house(x,y,s,t){at(x,y,s,0,()=>{const D='#1a0f2e',R='#ff7a8a';
  [-150,-50,50,150].forEach(a=>{lit(P(`M${a-9},0V-150H${a+9}V0Z`),D,R,-4,0)});
  line(P('M175,0L120,-150M205,0L150,-150M196,-24H166M184,-58H154M171,-92H142M159,-126H130'),'#241540',9);
  lit(P('M-190,-150H190V-172H-190Z'),'#2a1740',R,0,5);lit(P('M-165,-172V-310H165V-172Z'),'#2b1845',R,-5,0,'#1a0f2e');
  for(let i=-140;i<165;i+=28)line(P(`M${i},-174V-308`),'#1f1236',3);
  const f=.85+.15*Math.sin(t*9)*Math.sin(t*5.3);glow(-60,-245,170,'#ffb347',.55*f);fill(P('M-100,-285H-20V-205H-100Z'),'#ffc861');line(P('M-60,-285V-205M-100,-245H-20'),'#2b1845',7);
  fill(P('M50,-174V-290H115V-174Z'),'#150b26');
  lit(P('M-225,-296 Q-120,-330 -70,-440 H70 Q120,-330 225,-296 Z'),'#3a1c4e',R,-4,7,'#25123a');
  for(let k=0;k<4;k++)line(P(`M${-190+k*33},${-318-k*28} H${190-k*33}`),'#2a1440',4);
  line(P('M-70,-440L-100,-474M70,-440L100,-474'),'#3a1c4e',10)})}
// ---------- dog: sits facing right. o: head angle, mouth 0-1, ears 0-1 (1 = flat back), open eyes, tail, shake ----------
function dog(x,y,s,o){const F='#a8622f',D='#7a3f22',R=o.rim,B='#e9c08c';at(x+(o.shake||0),y,s,0,()=>{
  at(-92,-22,1,o.tail,()=>lit(P('M0,12 C-46,8 -84,-26 -78,-70 C-76,-84 -60,-82 -58,-68 C-56,-40 -34,-22 6,-18Z'),D,R));
  lit(P('M34,-96 L58,-8 Q60,0 82,-2 Q88,4 84,8 H36 L8,-80Z'),D,R);
  lit(P('M-98,4 C-128,-66 -84,-126 -40,-172 C-22,-196 6,-206 34,-190 C62,-172 66,-120 52,-72 C48,-46 44,-20 44,4Z'),F,R,-7,3,D);
  fill(P('M38,-172 C60,-140 58,-108 47,-74 C30,-92 24,-138 38,-172Z'),B);
  lit(P('M-104,6 C-122,-58 -76,-92 -36,-76 C-2,-62 0,-22 -20,-6 L6,-6 Q16,2 8,8 H-104Z'),F,R,-6,4,D);
  lit(P('M12,-100 L24,-10 Q26,-2 50,-3 Q58,3 52,8 H4 L-14,-90Z'),F,R);
  at(14,-186,1,o.head,()=>{
    const bark=o.mouth;
    at(34,-22,1,bark*.62,()=>{lit(P('M-20,-4 Q30,2 74,-8 Q84,0 74,10 Q30,24 -20,18Z'),D,R,-3,-3);if(bark>.2)fill(P('M0,-2 Q34,2 62,-6 Q46,10 4,10Z'),'#e8607a')});
    lit(P('M-44,22 C-66,-16 -52,-72 -6,-80 C24,-84 44,-66 56,-46 Q88,-44 104,-34 Q114,-22 102,-14 Q60,-4 32,-6 C18,14 -12,34 -44,22Z'),F,R,-6,5,D);
    fill(P('M50,-32 Q86,-38 103,-28 Q108,-20 100,-15 Q66,-6 40,-10Z'),B);fill(ell(103,-32,11,9),'#23121f');
    if(o.eye){const e=o.eye;fill(ell(26,-50,15*e,17*e),'#fff');fill(ell(26+(o.look||0)*6,-49,8.5*e,10*e),'#1c0d18');fill(ell(29+(o.look||0)*6,-54,3*e,3.4*e),'#fff');if(o.glint){g.globalAlpha=o.glint;fill(ell(27+(o.look||0)*6,-48,4.6*e,5*e),'#ff2f5e');g.globalAlpha=1}line(P('M10,-74 L36,-80'),D,6)}
    else line(P('M14,-48 Q26,-62 40,-50'),'#23121f',6);
    at(-22,-62,1,lerp(.1,-.75,o.ears),()=>lit(P('M-14,8 C-26,-26 -14,-62 -2,-70 C14,-72 24,-66 34,-46 C30,-42 22,-46 16,-44 C22,-22 20,4 12,14Z'),D,R));
  });
  fill(P('M-12,-196 Q14,-168 46,-172 L48,-156 Q12,-150 -22,-180Z'),'#d63a5e');fill(ell(34,-152,9,9),'#ffd166')})}
// ---------- man: stands facing right with a lantern ----------
function man(x,y,s,o){const S='#b87443',SD='#8d5330',R=o.rim,Y='#e8b23a',YD='#b47a26';at(x,y,s,0,()=>{
  [-26,26].forEach(a=>lit(P(`M${a-13},-40V-4 Q${a+20},-8 ${a+24},4H${a-15}Z`),SD,R));
  lit(P('M-62,-150 L-58,-28 Q0,-14 58,-28 L62,-150Z'),'#7d2d55',R,-6,0,'#571c40');
  g.save();g.clip(P('M-62,-150 L-58,-28 Q0,-14 58,-28 L62,-150Z'));for(let i=-60;i<70;i+=24)line(P(`M${i},-155V-10`),'#a24672',3);for(let j=-140;j<0;j+=26)line(P(`M-70,${j}H70`),'#a24672',3);g.restore();
  lit(P('M-68,-138 C-78,-210 -60,-268 -22,-280 H26 C62,-268 78,-208 68,-138 Q0,-124 -68,-138Z'),Y,R,-7,4,YD);
  line(P('M12,-276 V-140'),YD,4);
  at(0,-300+o.bob,1,o.tilt||0,()=>{
    lit(P('M-58,10 C-66,-40 -52,-84 0,-86 C52,-84 64,-40 58,6 C52,42 -50,44 -58,10Z'),S,R,-6,4,SD);
    lit(P('M-62,-44 C-60,-104 -34,-122 4,-122 C44,-122 62,-98 62,-46 Q0,-66 -62,-44Z'),'#1d2350',R,-6,4,'#12163a');
    fill(ell(-34,-6,10,14),SD);
    [6,38].forEach(a=>{const e=o.eye;fill(ell(a,-22,11*e,13*e),'#fff');fill(ell(a+o.look*5,-19+o.down*4,5.5,6.5),'#1c0d18')});
    line(P(`M-6,${-42-o.eye*4} L12,${-47-o.eye*5}M32,${-47-o.eye*5} L50,${-42-o.eye*4}`),'#2a1420',6);
    fill(P('M24,-12 Q36,-2 24,4 Q14,2 18,-6Z'),SD);
    fill(P('M22,8 Q2,2 -8,16 Q8,24 22,16 Q36,24 52,16 Q42,2 22,8Z'),'#2a1420');
    if(o.eye>1.2)fill(ell(22,28,8,7*(o.eye-1)*2),'#4a1420');
  });
  at(38,-236,1,o.arm,()=>{lit(P('M-16,-14 Q20,-20 84,10 Q92,18 84,26 Q40,26 -14,18Z'),Y,R,-3,5,YD);fill(ell(92,20,13,12),S);
    if(!o.free)at(96,30,1,-o.arm+o.swing,()=>{const f=.85+.15*Math.sin(o.t*11)*Math.sin(o.t*6.1);glow(0,52,330,'#ffb347',.5*f);glow(0,52,110,'#ffe08a',.8*f);
      line(P('M-16,24 Q0,-14 16,24'),'#2a1a14',5);fill(P('M-20,24H20L14,14H-14Z'),'#3a241a');fill(P('M-18,26H18V78H-18Z'),'#ffd97a');fill(P('M0,34 Q14,56 0,72 Q-14,56 0,34Z'),'#fff8dc');line(P('M-18,26V78M18,26V78'),'#3a241a',5);fill(P('M-22,78H22V90H-22Z'),'#3a241a')})})})}
// ---------- ghost ----------
function strand(x0,y0,x1,y1,w,b,t,i){const s=Math.sin(t*1.5+i*.9)*w*.55;return `M${x0-w/2},${y0} C${x0-w/2+b},${lerp(y0,y1,.35)} ${x1-w*.4+s},${lerp(y0,y1,.7)} ${x1+s},${y1} C${x1+w*.4+s},${lerp(y0,y1,.7)} ${x0+w/2+b},${lerp(y0,y1,.35)} ${x0+w/2},${y0}Z `}
function hand(s,c,R,cl){at(0,0,s,0,()=>{[-34,-13,9,30].forEach((a,i)=>{const L=[78,96,92,72][i],q=cl*(8+i*3);
  fill(P(`M${a*1.25-3-q},${L-6} L${a*1.4-q*2.2},${L+64} L${a*1.25+6-q},${L-4}Z`),'#e9dfe6');
  lit(P(`M${a*.7-9},8 Q${a*1.05-13},${L*.5} ${a*1.25-9-q},${L-4} Q${a*1.25+1-q},${L+8} ${a*1.25+9-q},${L-4} Q${a*1.05+10},${L*.45} ${a*.7+9},8Z`),c,R,-3,2);line(P(`M${a*1.12-6},${L*.5} h12`),'#6f8f86',3)});
  lit(P('M-34,-34 Q-42,10 -28,28 H26 Q40,8 26,-34Z'),c,R,-4,2)})}
function ghostHead(t,o){const K='#8fb3a4',KD='#5a7f78',R=o.rim,Hr='#140c22',Hl='#3a2458';
  let b='';for(let i=0;i<9;i++)b+=strand(-56+i*14,-128,-150+i*37,o.hair*(.82+.18*rnd(i)),62,(i-4)*17,t,i);lit(P(b),Hr,Hl,-5,0);
  lit(P('M-20,40 H22 L30,150 H-30Z'),KD,R);
  lit(P('M-80,-50 C-84,20 -56,84 -6,112 Q4,116 14,110 C62,80 86,20 80,-50 C74,-120 -74,-120 -80,-50Z'),K,R,-6,3,KD);
  fill(P('M18,4 C28,-26 66,-28 74,-6 C66,24 30,28 18,4Z'),'#20142e');fill(P('M-70,-6 C-60,-28 -26,-26 -16,4 C-28,28 -62,24 -70,-6Z'),'#20142e');
  const e=o.eye;if(e>0){glow(46,0,150*e+Math.sin(t*13)*5,'#ff3d6e',.75*e);fill(ell(46,-1,15,14*e),'#ffe3ea');fill(ell(46+(o.look||0)*6,1,6.5,8.5*e),'#c4002f');fill(ell(46+(o.look||0)*6,1,2.6,5*e),'#1a0010')}
  line(P('M22,26 Q34,40 50,40M-18,-30 L-4,-4M56,30 L66,18'),KD,4);
  fill(P('M-6,30 L2,46 L10,30 Q2,36 -6,30Z'),KD);
  const m=o.smile,mp=P(`M-34,${66-m*8} Q2,${74+m*4} 40,${62-m*14} Q${30},${80+m*26} 2,${82+m*28} Q-24,${80+m*22} -34,${66-m*8}Z`);fill(mp,'#1a0a18');
  if(m>.15){g.save();g.clip(mp);for(let i=-30;i<40;i+=11){fill(P(`M${i},${62-m*8} l5,${15+m*7} l5,${-15-m*7}Z`),'#efe6dc');fill(P(`M${i},${88+m*28} l5,${-13-m*6} l5,${13+m*6}Z`),'#d8cbc2')}g.restore()}
  let f='';f+=strand(-46,-112,-62,o.hair*.7,84,-16,t,2)+strand(-6,-116,-34,o.hair*.62,74,-26,t,4)+strand(66,-96,98,o.hair*.72,44,22,t,6)+strand(74,-104,122,o.hair*.6,34,26,t,7);lit(P(f),Hr,Hl,-4,0);
  lit(P('M-98,-30 C-108,-140 -46,-168 4,-166 C62,-166 108,-130 96,-34 C84,-78 56,-104 6,-116 C-30,-108 -70,-86 -98,-30Z'),Hr,'#7a4a9a',-4,7);
  [[-40,-150,-84,-60],[-10,-158,-40,-104],[36,-154,74,-92]].forEach(a=>line(P(`M${a[0]},${a[1]} Q${(a[0]+a[2])/2-8},${a[1]+20} ${a[2]},${a[3]}`),Hl,4))}
function ghost(x,y,s,t,o){const R=o.rim,D='#c9d3d8',DD='#7f94a6';at(x,y,s,o.lean,()=>{
  let hem='M-86,-560 C-150,-420 -170,-200 -200,40 ';for(let i=0;i<9;i++){const a=-200+i*48;hem+=`L${a+16},${80+rnd(i)*90+Math.sin(t*2+i)*12} L${a+46},${20+rnd(i+4)*34} `}hem+='C176,-200 150,-420 88,-560 Q0,-600 -86,-560Z';
  at(-74,-540,1,.28+Math.sin(t*1.1)*.03,()=>{lit(P('M-34,-8 Q-52,150 -40,290 L-64,330 L-30,316 L-10,344 L4,300 Q26,140 34,0Z'),D,R,-5,2,DD);at(-20,318,1,.05,()=>hand(.85,'#8fb3a4',R,.2))});
  lit(P(hem),D,R,-8,3,DD);
  line(P('M-40,-480 C-60,-300 -80,-150 -92,20M30,-470 C46,-300 60,-160 60,30M-4,-420 C-8,-260 -14,-120 -14,20'),'#93a6b5',6);
  [[-60,-240,34],[40,-150,28],[70,-300,20]].forEach(a=>fill(P(`M${a[0]},${a[1]} l${a[2]},14 l-12,30 l-${a[2]*.7},-8Z`),'#4a5a70'));
  at(0,-640,1,o.tilt,()=>ghostHead(t,{...o,hair:o.hair||520}));})}
function ghostArm(x,y,s,t,o){const R=o.rim,D='#c9d3d8',DD='#7f94a6';at(x,y,s,o.lean,()=>{if(o.reach>0)at(74,-540,1,lerp(.1,-.46,o.reach),()=>{lit(P('M-34,16 Q-40,-40 -4,-46 Q32,-46 36,4 Q50,120 42,276 L26,322 L8,292 L-24,308 L-6,262 Q-18,130 -34,16Z'),D,R,-5,2,DD);at(18,292,1,lerp(0,.55,o.reach),()=>{lit(P('M-14,-40 L-12,70 H16 L18,-40Z'),'#8fb3a4',R);at(2,92,1,0,()=>hand(.95,'#8fb3a4',R,.3+.7*Math.abs(Math.sin(t*3))))})})})}
// ---------- captions ----------
function caption(t,words){const sets=[];words.forEach(w=>{const l=sets[sets.length-1];l&&l.length<(words.filter(q=>q.line===w.line).length===4?2:3)&&l[0].line===w.line?l.push(w):sets.push([w])});
  const set=sets.find((q,i)=>t>=q[0].s-.05&&t<Math.min(q[q.length-1].e+.35,sets[i+1]?sets[i+1][0].s-.05:1e9));if(!set)return;
  let size=window.CAPSIZE||104;g.font=`${size}px Cap`;const gap=26,wd=()=>set.reduce((a,w)=>a+g.measureText(w.w).width,0)+gap*(set.length-1);while(wd()>900){size-=4;g.font=`${size}px Cap`}
  let x=(W-wd())/2;const y=window.CAPY||1470;g.textBaseline='alphabetic';g.textAlign='center';
  set.forEach(w=>{const m=g.measureText(w.w).width,on=t>=w.s&&t<w.e,p=on?1+.1*Math.sin(clamp((t-w.s)/.16)*Math.PI):1;at(x+m/2,y,p,0,()=>{g.lineJoin='round';g.lineWidth=window.CAPSIZE?14:24;g.strokeStyle='#0b0616';g.strokeText(w.w,0,0);g.fillStyle=on?'#ffd44d':'#fff';g.globalAlpha=1;g.fillText(w.w,0,0)});x+=m+gap})}
function vignette(a){const d=g.createRadialGradient(540,900,500,540,960,1250);d.addColorStop(0,'#05020a00');d.addColorStop(1,'#05020a');g.save();g.globalAlpha=a;g.fillStyle=d;g.fillRect(0,0,W,H);g.restore()}
function camera(cx,cy,z,f){g.save();g.translate(540,960);g.scale(z,z);g.translate(-cx,-cy);f();g.restore()}
// ---------- more props ----------
const hx=c=>[1,3,5].map(i=>parseInt(c.slice(i,i+2),16)),mix=(a,b,t)=>{const p=hx(a),q=hx(b);return '#'+p.map((v,i)=>Math.round(lerp(v,q[i],clamp(t))).toString(16).padStart(2,'0')).join('')};
function flash(a,c='#ff3d6e'){if(a>0){g.globalAlpha=a;g.fillStyle=c;g.fillRect(-300,-300,W+600,H+600);g.globalAlpha=1}}
function petal(x,y,r,k,s=1){at(x,y,s,r,()=>{fill(P('M0,-24 C22,-14 20,16 0,26 C-18,14 -20,-14 0,-24Z'),mix('#fff3e6','#5a4326',k));fill(P('M0,0 C8,8 6,18 0,26 C-6,18 -8,8 0,0Z'),mix('#ffd44d','#33260f',k))})}
function petals(t,n,k,seed=0){for(let i=0;i<n;i++){const p=(rnd(i+seed)+t*(.06+.05*rnd(i+9)))%1;petal(rnd(i+40+seed)*W*1.2-100+Math.sin(t+i)*70+p*120,p*1500-60,t*(rnd(i)-.5)*2+i,k,.8+rnd(i+4)*.7)}}
function flower(x,y,s){at(x,y,s,0,()=>{for(let i=0;i<5;i++)at(0,0,1,i*TAU/5,()=>fill(P('M0,0 C-16,-10 -12,-34 2,-36 C16,-32 14,-10 0,0Z'),'#fff3e6'));fill(ell(0,0,8,8),'#ffd44d')})}
function redEye(x,y,s,o,t){if(o<=0)return;glow(x,y,150*s,'#ff3d6e',.8*o);fill(ell(x,y,20*s,17*s*o),'#ffe3ea');fill(ell(x,y,8*s,11*s*o),'#c4002f');fill(ell(x,y,3*s,7*s*o),'#1a0010')}
function room(c,t){g.fillStyle=c.wall;g.fillRect(-300,-300,W+600,H+600);for(let x=-240;x<W+300;x+=90)line(P(`M${x},-300V1262`),c.gap,6);
  lit(P('M-300,180H1380V214H-300Z'),c.beam,c.rim,0,6);
  g.fillStyle=c.floor;g.fillRect(-300,1262,W+600,1200);for(let i=0;i<7;i++)line(P(`M-300,${1262+i*i*17+8}H1380`),c.gap,5);lit(P('M-300,1240H1380V1268H-300Z'),c.beam,c.rim,0,6)}
function windowAt(x,y,w,h,c,inside){const q=P(`M${x},${y}h${w}v${h}h${-w}Z`);g.save();g.clip(q);inside();g.restore();line(q,c.beam,26);line(P(`M${x+w/2},${y}v${h}M${x},${y+h/2}h${w}`),c.beam,12);line(P(`M${x-13},${y+h+13}h${w+26}`),c.rim,5)}
const COLD={wall:'#1c1440',gap:'#150e32',beam:'#2f1d5a',rim:'#8d7be0',floor:'#120b2a'},WARM={wall:'#7a3a32',gap:'#672e2a',beam:'#97503a',rim:'#ffbf7a',floor:'#4a2028'};
function banana(x,y,h,sw,c,seed=0){lit(P(`M${x-46},${y} C${x-34},${y-h*.4} ${x-30},${y-h*.8} ${x-22},${y-h} H${x+22} C${x+30},${y-h*.8} ${x+34},${y-h*.4} ${x+46},${y}Z`),c.trunk,c.rim,-6,0,c.trunk2);
  for(let k=1;k<5;k++)line(P(`M${x-34},${y-h*k*.19} q34,18 62,-14`),c.trunk2,5);
  const A=[-2.95,-.15,-2.45,-.7,-2.0,-1.15,-1.58];A.forEach((a,i)=>at(x,y-h+8,(.85+.25*rnd(seed+i))*h/620,a+Math.sin(sw+i*1.3)*.035,()=>{const f=Math.cos(a)<0?-1:1;g.scale(1,f);
    lit(P('M0,0 C50,-92 230,-118 390,34 C250,72 90,66 0,0Z'),i%2?c.leaf:c.leaf2,c.rim,-3,5);line(P('M0,0 Q190,-34 380,32'),c.rib,6);[90,150,210,270].forEach(q=>line(P(`M${q},${-22+q*.04} l26,-46M${q},${-14+q*.05} l24,38`),c.rib,3))}))}
const BDAY={trunk:'#a9b45a',trunk2:'#7f8c3e',leaf:'#3fae5a',leaf2:'#2f9650',rib:'#8fdc7a',rim:'#e6ff9a'},BNIGHT={trunk:'#1f4a4a',trunk2:'#143438',leaf:'#0f5550',leaf2:'#0b4244',rib:'#1f7a70',rim:'#6fe0cf'};
function woman(x,y,s,o){const S='#c98455',SD='#a3633c',R=o.rim,Hr='#1b1024',Hl='#53305e',D=o.dress||'#f3ece4',DD=o.dress2||'#c9b8c4',b=o.bob||0;at(x,y,s,o.lean||0,()=>{
  if(!o.back)lit(P('M-78,-480 C-92,-590 92,-590 78,-480 C100,-380 104,-290 92,-210 Q0,-184 -92,-210 C-104,-290 -100,-380 -78,-480Z'),Hr,Hl,-5,3);
  lit(P('M-20,-412 H20 L28,-366 H-28Z'),SD,R);
  lit(P(`M-34,-386 C-104,-374 -102,-262 -84,-196 C-96,-120 -112,-50 -122,0 Q0,${20+Math.sin((o.t||0)*2)*4} 122,0 C112,-50 96,-120 84,-196 C102,-262 104,-374 34,-386 Q0,-350 -34,-386Z`),D,R,-7,3,DD);
  line(P('M-60,-190 Q0,-172 60,-190M-40,-170 L-58,-10M36,-170 L56,-10M-2,-166V0'),DD,5);
  if(!o.back){lit(P('M-88,-350 C-112,-290 -96,-236 -8,-222 L-4,-252 C-56,-264 -62,-300 -54,-344Z'),D,R,-3,4,DD);if(!o.oneArm)lit(P('M88,-350 C112,-290 96,-236 8,-222 L4,-252 C56,-264 62,-300 54,-344Z'),D,R,-3,4,DD);fill(ell(o.oneArm?4:0,-236,22,15),S);
   at(0,b,1,o.tilt||0,()=>{lit(P('M-60,-500 C-64,-440 -34,-394 0,-390 C34,-394 64,-440 60,-500 C56,-564 -56,-564 -60,-500Z'),S,R,-5,3,SD);
    [-25,25].forEach(a=>{if(o.blink)line(P(`M${a-13},-476 q13,10 26,0`),'#1b1024',5);else{fill(P(`M${a-15},-476 q15,-19 30,0 q-15,13 -30,0Z`),'#fff');fill(ell(a+(o.look||0)*4,-477,6.5,8),o.iris||'#2a1420');fill(ell(a+2+(o.look||0)*4,-480,2,2.4),'#fff');line(P(`M${a-17},-476 q17,-21 33,-1`),'#1b1024',5)}line(P(`M${a-15},-502 q15,-11 29,-1`),'#1b1024',5)});
    fill(ell(-36,-450,11,7),'#d9705a88');fill(ell(36,-450,11,7),'#d9705a88');line(P('M-3,-458 q5,7 9,0'),SD,4);
    fill(P(`M-19,-433 Q0,${-441} 19,-433 Q0,${-412+(o.smile||0)*6} -19,-433Z`),'#a8283f');
    lit(P('M2,-552 C-38,-546 -62,-508 -66,-446 C-92,-566 -44,-592 2,-592 C48,-592 92,-566 66,-446 C62,-508 42,-546 2,-552Z'),Hr,Hl,-4,5);flower(-62,-520,.75)});
   if(o.scarf){lit(P('M-46,-398 Q0,-366 46,-398 L52,-362 Q0,-326 -52,-362Z'),'#c22f55','#ff9fb4',-3,5,'#8c1c3c');lit(P('M24,-366 L52,-268 L22,-258 L8,-352Z'),'#c22f55','#ff9fb4',-3,4)}
  }else{lit(P('M-76,-470 C-94,-596 94,-596 76,-470 C100,-370 102,-270 88,-150 L62,-172 L40,-138 L14,-166 L-12,-136 L-40,-168 L-64,-142 L-88,-160 C-102,-270 -100,-370 -76,-470Z'),Hr,Hl,-6,4);[-40,-8,30].forEach(a=>line(P(`M${a*.6},-556 C${a*1.3},-440 ${a*1.2},-300 ${a},-190`),Hl,4));flower(-60,-520,.75)}
 })}
function nail(){lit(P('M-13,0 L-9,250 L0,292 L9,250 L13,0Z'),'#8a8fa3','#f2f6ff',-7,0,'#565b70');lit(P('M-40,-20 Q0,-34 40,-20 L36,4 Q0,14 -36,4Z'),'#a5aabd','#fff',-3,5,'#666b80')}
function rays(x,y,c,t,n=14){g.save();g.translate(x,y);g.rotate(t*.12);g.globalAlpha=.16;for(let i=0;i<n;i++){g.rotate(TAU/n);fill(P('M0,0 L-90,-1500 L90,-1500Z'),c)}g.restore()}
function neckView(k,t){  // back of her neck; k: 0 ghost, 1 human
  const S=mix('#8fb3a4','#c98455',k),SD=mix('#5a7f78','#a3633c',k),R=mix('#d8fff4','#ffcf9a',k);
  lit(P('M-420,900 C-400,560 -230,470 -110,420 H110 C230,470 400,560 420,900Z'),mix('#c9d3d8','#d9546e',k),R,-8,8,mix('#7f94a6','#9c2f50',k));
  lit(P('M-118,-40 C-104,180 -120,330 -190,440 Q0,540 190,440 C120,330 104,180 118,-40Z'),S,R,-8,3,SD);line(P('M0,250V420'),SD,7);
  fill(ell(0,-180,220,238),'#140c22');const w=Math.sin(t*1.5)*6;lit(P(`M-10,-420 C-330,-420 -330,-60 -300,200 C-290,460 ${-330+w},640 -300,820 C-240,700 -190,520 -170,330 C-150,180 -120,120 -14,60Z`),'#140c22','#5a3a7a',-6,6);lit(P(`M10,-420 C330,-420 330,-60 300,200 C290,460 ${330+w},640 300,820 C240,700 190,520 170,330 C150,180 120,120 14,60Z`),'#140c22','#5a3a7a',-6,6);
  [-190,-120,-60,60,120,190].forEach(a=>line(P(`M${a*.25},-400 C${a*1.4},-260 ${a*1.5},0 ${a*1.35},${170-Math.abs(a)*.4}`),'#3a2458',6))}
// ---------- engine: a story file defines cuts() -> [[start time, draw(t), {dip, vig}]...] ----------
let L={},CUT=[],END=0;   // L.<line id> = {s, e}: when that spoken line starts and ends
const warp=(t,m)=>{for(let i=1;i<m.length;i++)if(t<m[i][0]||i===m.length-1){const[a,b]=[m[i-1],m[i]];return b[1]+(t-b[0])*(t<a[0]||t>b[0]?1:(b[1]-a[1])/(b[0]-a[0]))+(t<a[0]?(a[1]-a[0])-(b[1]-b[0]):0)}};
window.setup=(lines,end)=>{END=end;lines.forEach(l=>L[l.id]=l);CUT=cuts()};
window.render=(t,words)=>{g.setTransform(1,0,0,1,0,0);g.globalAlpha=1;g.fillStyle='#000';g.fillRect(0,0,W,H);let i=CUT.length-1;while(CUT[i][0]>t)i--;const o=CUT[i][2]||{},d=t-CUT[i][0];CUT[i][1](t);vignette(o.vig??.8);
 if(o.dip&&d<o.dip){g.globalAlpha=.6*(1-d/.2);g.fillStyle='#05020a';g.fillRect(0,0,W,H);g.globalAlpha=1}
 if(window.post)post(t);caption(t,words)};
window.ready=Promise.all([document.fonts.load('80px Cap'),document.fonts.load('80px Title')]);
