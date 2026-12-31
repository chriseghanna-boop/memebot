// Shared film look for the 2D folk stories: blur, fog, dust, light beams, glow and grain, hand-held camera, plus a boy and a bed.
// A story loads it with document.write on its first line.
const cv=(w,h)=>{const c=document.createElement('canvas');c.width=w;c.height=h;return c},INK='#04060b';
// soft(k,fn): draw fn out of focus. Bigger k = blurrier.
const SB={};function soft(k,fn){const key=k+'_'+(soft.d=(soft.d||0)+1),b=SB[key]||(SB[key]=[cv(W/k,H/k),cv(W/k,H/k)]),o=g,m=o.getTransform(),a=b[0].getContext('2d'),c=b[1].getContext('2d');
  a.setTransform(1,0,0,1,0,0);a.clearRect(0,0,W,H);a.globalAlpha=1;a.setTransform(new DOMMatrix([1/k,0,0,1/k,0,0]).multiply(m));g=a;fn();g=o;soft.d--;
  c.clearRect(0,0,W,H);c.filter='blur(1.6px)';c.drawImage(b[0],0,0);c.filter='none';o.save();o.setTransform(1,0,0,1,0,0);o.imageSmoothingQuality='high';o.drawImage(b[1],0,0,W,H);o.restore()}
// fog: tileable cloud noise, tinted
const FOGN=(()=>{const n=512,v=new Float32Array(n*n);[[4,.5],[8,.27],[16,.14],[32,.09]].forEach(([f,a],o)=>{const q=(i,j)=>rnd((i%f)*57+(j%f)*131+o*977+3);for(let y=0;y<n;y++)for(let x=0;x<n;x++){const u=x/n*f,w=y/n*f,i=u|0,j=w|0,s=(u-i)**2*(3-2*(u-i)),r=(w-j)**2*(3-2*(w-j));v[y*n+x]+=a*lerp(lerp(q(i,j),q(i+1,j),s),lerp(q(i,j+1),q(i+1,j+1),s),r)}});return v})(),FC={};
function fogTile(c){if(FC[c])return FC[c];const n=512,q=cv(n,n),x=q.getContext('2d'),d=x.createImageData(n,n),[r,gg,b]=hx(c);for(let i=0;i<n*n;i++){d.data[i*4]=r;d.data[i*4+1]=gg;d.data[i*4+2]=b;const y=(i/n|0)/n;d.data[i*4+3]=255*ease(FOGN[i],.36,.74)*Math.sin(Math.PI*y)**1.2}x.putImageData(d,0,0);return FC[c]=q}
function fog(y,h,c,a,t,v=30,w=1500){const q=fogTile(c),o=((t*v)%w+w)%w;g.save();g.globalAlpha=a;for(let x=-w-300+o;x<1500;x+=w)g.drawImage(q,x,y-h/2,w+1,h);g.restore()}
function dust(t,n,c,x0,y0,w,h){for(let i=0;i<n;i++){g.globalAlpha=.55*Math.max(0,Math.sin(t*.9+i*2.3));const r=1.5+3.2*rnd(i+4);fill(ell(x0+((rnd(i)*w+t*(8+14*rnd(i+9)))%w),y0+((rnd(i+60)*h+Math.sin(t*.5+i)*30-t*9*rnd(i+2))%h+h)%h,r,r),c)}g.globalAlpha=1}
function grad(x0,y0,x1,y1,s){const d=g.createLinearGradient(x0,y0,x1,y1);s.forEach(([o,c])=>d.addColorStop(o,c));return d}
function add(f){g.save();g.globalCompositeOperation='screen';f();g.restore()}
// final pass on every frame: light bleeds, corners fall away, film grain
const PB=[cv(135,240),cv(135,240)],GR=[0,1,2].map(k=>{const c=cv(256,256),x=c.getContext('2d'),d=x.createImageData(256,256);for(let i=0;i<65536;i++){const v=rnd(i+k*70001)*255;d.data[i*4]=d.data[i*4+1]=d.data[i*4+2]=v;d.data[i*4+3]=255}x.putImageData(d,0,0);return c});
window.post=t=>{const a=PB[0].getContext('2d'),b=PB[1].getContext('2d');a.imageSmoothingQuality='high';a.drawImage(C,0,0,135,240);b.filter='blur(5px)';b.drawImage(PB[0],0,0);b.filter='none';
  g.save();g.setTransform(1,0,0,1,0,0);g.imageSmoothingQuality='high';g.globalCompositeOperation='screen';g.globalAlpha=.42;g.drawImage(PB[1],0,0,W,H);
  g.globalCompositeOperation='overlay';g.globalAlpha=.13;const f=Math.floor(t*15),ox=rnd(f)*300,oy=rnd(f+5)*300;for(let x=-ox;x<W;x+=384)for(let y=-oy;y<H;y+=384)g.drawImage(GR[f%3],x,y,384,384);g.restore();
  const k=1-ease(t,0,.25);if(k>0){g.globalAlpha=k*.15;g.fillStyle='#000';g.fillRect(0,0,W,H);g.globalAlpha=1}};
const drift=(t,k=1)=>[540+(Math.sin(t*.7)*9+Math.sin(t*1.9+1)*3)*k,960+(Math.cos(t*.6)*8+Math.sin(t*2.3)*3)*k];   // hand-held camera
function shot(t,z,f,dx=0,dy=0){const[a,b]=drift(t);camera(a+dx,b+dy,z,f)}
function fingers(x,y,s,a,c,rim){at(x,y,s,a,()=>{lit(P('M-15,-30 C-22,0 -18,16 -13,24 L-26,84 L-9,42 L-8,112 L1,46 L10,108 L13,42 L28,82 L17,20 C20,4 18,-14 14,-30Z'),c,rim,-3,1)})}
// ---------- the boy ----------
function boyHead(t,o={}){const R=o.rim||'#ffcf8a',c=o.c||'#0a0d14';lit(P('M-66,20 C-84,-30 -78,-92 -40,-112 L-34,-134 L-14,-116 L4,-142 L18,-114 L44,-128 L46,-104 C80,-84 84,-30 66,20 C50,64 -50,64 -66,20Z'),c,R,o.dx??-6,5);lit(ell(-74,-16,12,18),c,R,-3,2);lit(ell(74,-16,12,18),c,R,3,2);
  if(o.face){const e=o.eye??1,K=o.skin||'#8d9099',KD=mix(K,'#0a0d14',.42),H='#0f0d12';
    [-74,74].forEach(a=>lit(ell(a,-12,12,18),KD,R,a>0?-4:-2,2));lit(P('M-66,-20 C-70,26 -44,66 0,68 C44,66 70,26 66,-20 C64,-92 -64,-92 -66,-20Z'),K,R,-5,3,KD);
    lit(P('M-72,-14 C-88,-60 -76,-104 -42,-116 L-32,-136 L-12,-120 L6,-144 L20,-118 L46,-130 L48,-108 C82,-90 86,-50 72,-14 C68,-40 58,-52 44,-56 L30,-46 L16,-60 L-6,-48 L-20,-62 L-40,-50 C-56,-46 -66,-34 -72,-14Z'),H,R,-5,5);
    [-26,26].forEach(a=>{const w=13,h=9*e;fill(ell(a,-8,w,h),'#dfe3e6');g.save();g.clip(ell(a,-8,w,h));fill(ell(a+(o.look||0)*5,-8,6.5,6.5),'#1c1210');g.restore();line(P(`M${a-14},${-9-h*.4} Q${a},${-12-h} ${a+14},${-9-h*.4}`),H,4);line(P(`M${a-15},${-27-e*3+(a<0?-e*2+2:-e*5+5)} Q${a},${-36-e*4} ${a+15},${-27-e*3+(a<0?-e*5+5:-e*2+2)}`),H,6)});
    line(P('M-3,8 Q8,18 -2,20'),KD,4);if(o.smile)line(P('M-20,36 Q0,52 20,36'),'#3a1f22',5);else fill(ell(0,42,o.gasp?9:11,o.gasp?12:2.5),'#2a1418')}}
function boyBack(x,y,s,t,o={}){const R=o.rim||'#a8cde8',c=o.c||'#070a10';at(x,y,s,0,()=>{lit(P('M-44,-10 C-110,6 -138,70 -146,190 L-150,520 H150 L146,190 C138,70 110,6 44,-10Z'),c,R,-5,5);[-60,0,60].forEach(a=>line(P(`M${a},30 V520`),mix(c,R,.12),6));at(0,-70+Math.sin(t*1.6)*3,1.05,o.tilt||0,()=>boyHead(t,{rim:R,c}))})}
const NIGHT=[[0,'#04070f'],[.5,'#0c1a2c'],[1,'#27425a']];
const arch=(x,y,w,h)=>P(`M${x-w/2},${y}V${y-h+w/2}A${w/2},${w/2} 0 0 1 ${x+w/2},${y-h+w/2}V${y}Z`);
function cypress(x,y,h,c,rim,sw=0){lit(P(`M${x},${y} C${x-h*.16},${y-h*.2} ${x-h*.1},${y-h*.7} ${x+sw},${y-h} C${x+h*.1},${y-h*.7} ${x+h*.16},${y-h*.2} ${x},${y}Z`),c,rim,-4,3)}
function ridge(y,amp,seed,c){let d=`M-300,${y}`;for(let x=-300;x<=1400;x+=85)d+=` L${x},${y-amp*(.35+.65*rnd(seed+x))*(.6+.4*Math.sin(x*.004+seed))}`;fill(P(d+' V2300 H-300Z'),c)}
function bed(x,y,s,c,rim){at(x,y,s,0,()=>{lit(P('M-400,60V-250Q-370,-290 -340,-250V60Z'),INK,rim,-5,3);lit(P('M350,60V-130Q375,-160 400,-130V60Z'),INK,rim,-5,3);lit(P('M-350,-96 Q0,-130 360,-90 V20 H-350Z'),c,rim,0,8);lit(P('M-330,-96 C-340,-160 -200,-172 -170,-104 Q-240,-84 -330,-96Z'),mix(c,rim,.4),rim,0,7);fill(P('M-350,14H360V36H-350Z'),INK);[-200,-60,90,230].forEach(a=>line(P(`M${a},-104 Q${a+26},-50 ${a+4},16`),mix(c,rim,.16),6))})}

const MR='#cfe6f5';
// ---------- faces: one drawing for the real mum and for her ----------
// o: skin, dark (shadow side), rim, eye 'brown'|'white', open (eyes 0-1), smile 0-1, mouth 0-1 (open), look, brow, scarf / hair, wet
function face(t,o={}){const K=o.skin||'#a9c3cc',D=o.dark||mix(K,'#06121c',.62),R=o.rim||MR,sm=o.smile||0,mo=o.mouth||0,op=o.open??1,w=o.eye==='white',B=mix(D,'#050a10',.55);
  const F=P('M-90,-44 C-96,44 -58,124 0,134 C58,124 96,44 90,-44 C86,-152 -86,-152 -90,-44Z');
  g.save();g.clip(F);g.fillStyle=grad(-95,0,95,0,[[0,mix(K,R,.45)],[.3,K],[.68,mix(K,D,.6)],[1,D]]);g.fillRect(-120,-170,240,330);
   soft(6,()=>{g.globalAlpha=w?.75:.35;[-1,1].forEach(q=>fill(ell(q*38,-12,34,w?30:22),B));g.globalAlpha=.4;fill(P('M8,-10 C22,20 26,40 10,52 C30,52 34,20 26,-14Z'),D);[-1,1].forEach(q=>fill(ell(q*70,48,22,50,q*.35),D));g.globalAlpha=.35;fill(ell(0,106,34,12),D);g.globalAlpha=1});g.restore();
  // eyes
  [-1,1].forEach(q=>at(q*38,-12,1,q*(w?.1:.05),()=>{const h=16*op,E=P(`M-24,2 Q-4,${-h*1.35} 24,${-3} Q4,${h*.95} -24,2Z`);if(op>.06){if(w)glow(0,0,70,'#d8f6ff',.6*op);fill(E,w?'#f2fcff':'#e9e4dc');g.save();g.clip(E);if(w){fill(ell((o.look||0)*6,-1,4,4),'#8fb4c0')}else{fill(ell((o.look||0)*8,-2,11,12),'#3a2214');fill(ell((o.look||0)*8,-2,5,6),'#0c0705');fill(ell((o.look||0)*8-4,-6,3,3),'#fff')}g.globalAlpha=.5;fill(P(`M-26,-20H26V${-h*.55}Q0,${-h*.95} -26,${-h*.3}Z`),B);g.globalAlpha=1;g.restore()}
    line(P(`M-26,3 Q-4,${-h*1.4-1} 26,-4`),'#07090d',6);if(!w)line(P('M-26,3 L-33,0'),'#07090d',4);line(P(`M-18,${6+h*.4} Q2,${8+h*.6} 20,${2+h*.3}`),mix(D,'#07090d',.3),2.5);
    const b=o.brow||0;line(P(`M${-q*20-2},${-31-b*q*0-(b>0?b*11:0)} Q0,${-41-Math.abs(b)*4} ${q*30},${-30+b*5}`),'#0a0c10',w?5:7)}));
  line(P('M-9,40 Q-4,48 2,46 Q9,48 12,40'),D,4);line(P('M7,-4 C10,14 16,28 13,36'),mix(K,D,.75),4);
  // mouth: grows far too wide when she smiles
  const mw=lerp(25,66,sm),up=lerp(1,24,sm),mh=lerp(4,20,mo)+sm*12,lip=w?'#51303c':'#8a4a42',M=P(`M${-mw},${78-up} Q0,${76+sm*8-mo*6} ${mw},${78-up} Q${mw*.45},${82+mh*1.5} 0,${82+mh*1.6} Q${-mw*.45},${82+mh*1.5} ${-mw},${78-up}Z`);
  if(mo>.05||sm>.15){fill(M,'#12060a');g.save();g.clip(M);if(sm>.15)for(let i=-7;i<8;i++){fill(P(`M${i*9.4-4.7},${60-up*.4}h9l-1.5,${26+sm*8-Math.abs(i)}q-3,4 -6,0Z`),i%2?'#d5dcd8':'#c3ccc9')}else fill(P(`M-14,74H14V${80+mo*3}H-14Z`),'#d9d4cc');g.restore();line(M,lip,sm>.15?4:7)}
  else{fill(P(`M${-mw},79 Q-9,68 0,73 Q9,68 ${mw},79 Q0,${84} ${-mw},79Z`),lip);fill(P(`M${-mw},79 Q0,83 ${mw},79 Q10,95 0,95 Q-10,95 ${-mw},79Z`),mix(lip,K,.25))}
  if(o.wet)for(let i=0;i<7;i++){const x=[-70,-48,-16,22,58,74,-60][i],k=(t*(.12+.08*rnd(i))+rnd(i+3))%1,y=-90+k*210;g.globalAlpha=.75*Math.sin(k*Math.PI);line(P(`M${x},${y-16}V${y}`),'#e4f6ff',2.5);fill(ell(x,y,3.6,5),'#f2fcff');g.globalAlpha=1}}
const hairBack=(t,len,R)=>{fill(ell(0,-58,120,112),'#05080d');let d='';for(let i=0;i<11;i++){const a=(i-5)/5;d+=strand(a*66,-110,a*(150+20*Math.sin(t*.8+i)),len*(.86+.14*rnd(i)),64,a*46,t*.6,i)}lit(P(d),'#05080d',R,-4,0)};
function hairFront(t,len,R){lit(P(strand(-84,-80,-104,len,44,-14,t*.6,1)+strand(-62,-120,-86,len*.72,26,-26,t*.6,2)+strand(88,-80,108,len,46,14,t*.6,3)+strand(60,-122,92,len*.6,24,26,t*.6,4)),'#05080d',R,-4,0);fill(P('M-98,20 C-112,-90 -80,-160 0,-164 C80,-160 112,-90 98,20 C96,-50 70,-104 4,-130 C-64,-104 -94,-50 -98,20Z'),'#05080d');
  [[-30,-156,-92,-40],[-8,-160,-70,-96],[24,-156,84,-70],[44,-150,98,-20]].forEach(q=>line(P(`M${q[0]},${q[1]} Q${(q[0]+q[2])/2-6},${q[1]+16} ${q[2]},${q[3]}`),mix('#05080d',R,.38),3.5));line(P('M-60,-128 C-34,-150 -18,-154 0,-155'),R,3)}
const bust=(sk,R,G)=>{lit(P('M-46,90 C-42,160 -46,196 -120,226 L0,330 L120,226 C46,196 42,160 46,90Z'),mix(sk,'#0b1c28',.42),R,-4,0,mix(sk,'#06121c',.75));soft(6,()=>{g.globalAlpha=.6;fill(ell(4,138,52,30),'#06121c');g.globalAlpha=1});lit(P('M-104,216 C-190,246 -238,320 -250,520 H250 C238,320 190,246 104,216 Q0,312 -104,216Z'),G,R,-5,4,mix(G,'#04101a',.7));[-120,-50,30,110].forEach(a=>line(P(`M${a},${280+Math.abs(a)*-.1} L${a*1.3},520`),mix(G,'#04101a',.5),5))};
function scarf(R,c,front){if(!front){lit(P('M-126,40 C-150,-90 -110,-190 0,-196 C110,-190 150,-90 126,40 C140,150 190,230 220,320 H-220 C-190,230 -140,150 -126,40Z'),c,R,-7,5,mix(c,'#04070c',.6));return}
  const q=P('M-126,40 C-150,-90 -110,-190 0,-196 C110,-190 150,-90 126,40 C132,120 90,170 0,176 C-90,170 -132,120 -126,40ZM-84,-30 C-88,50 -54,116 0,126 C54,116 88,50 84,-30 C78,-128 -78,-128 -84,-30Z');g.fillStyle=grad(-130,0,130,0,[[0,mix(c,R,.3)],[.35,c],[1,mix(c,'#04070c',.7)]]);g.fill(q,'evenodd');[[-104,-60,-60,-168],[-116,30,-70,150],[106,-50,66,-160],[112,60,60,152]].forEach(a=>line(P(`M${a[0]},${a[1]} Q${a[0]*1.05},${(a[1]+a[3])/2} ${a[2]},${a[3]}`),mix(c,'#04070c',.45),5));line(P('M-126,40 C-150,-90 -110,-190 0,-196'),R,4)}
function omarBody(t,R,sk){lit(P('M-44,-10 C-110,6 -138,70 -146,190 L-150,620 H150 L146,190 C138,70 110,6 44,-10Z'),'#8d9aa2',R,-6,5,'#26343e');line(P('M-26,-4 Q0,30 26,-4M0,22V130'),'#33434d',6);[-84,84].forEach(a=>line(P(`M${a},60V600`),'#4a5a64',6));}
function handOn(x,y,s,a,K,R,t,wet){at(x,y,s,a,()=>{[[-46,0,.32,92],[-18,-4,.1,112],[12,-4,-.08,108],[40,2,-.26,88]].forEach(([q,z,r,l])=>at(q,z,1,r,()=>{lit(P(`M-14,-10 C-17,${l*.5} -14,${l-14} 0,${l} C14,${l-14} 17,${l*.5} 14,-10Z`),K,R,-4,2,mix(K,'#06121c',.6));line(P(`M-8,${l*.48} h16`),mix(K,'#06121c',.4),3);fill(ell(0,l-15,7,10),mix(K,R,.55))}));lit(P('M-66,14 C-78,-30 -66,-90 -44,-150 H44 C66,-90 74,-30 60,14 C40,34 -44,34 -66,14Z'),K,R,-6,4,mix(K,'#06121c',.6));
   if(wet)for(let i=0;i<6;i++){const q=(t*.9+rnd(i))%1,xx=[-52,-16,14,46,-34,28][i];g.globalAlpha=.9;fill(ell(xx,96+q*q*420,5,9),'#e4f6ff');g.globalAlpha=1;fill(ell(xx,-40+30*rnd(i+5),4,6),'#e4f6ff')}})}
const SUNR='#ffe9c4';
// people, y = feet, about 330 high
function person(x,y,s,o={},t=0){const K=o.skin||'#c98f66',R=o.rim||SUNR,w=o.walk?Math.sin(t*(o.run?13:7)+(o.p||0)):0,A=o.run?.85:.42;at(x,y+(o.run?-Math.abs(w)*14:0),s*(o.f||1)===s?s:[s*o.f,s],o.lean||0,()=>{const leg=(q,a,c)=>at(q*15,-150,1,a,()=>{lit(P('M-15,0H15L11,140 Q14,150 24,152H-11Z'),c,R,-3,2);lit(P('M-20,-14H20L19,66H-19Z'),o.short||'#33566e',R,-3,2)});
  leg(1,-w*A,mix(K,'#2a1610',.35));leg(-1,w*A,K);const arm=(q,a,c)=>at(q*36,-268,1,a,()=>{line(P('M0,0V52'),o.shirt||'#d9604c',25);line(P(`M0,46 L${q*4},112`),c,17)});
  arm(1,o.up?-2.7+w*.3:w*A-.12,mix(K,'#2a1610',.35));lit(P('M-42,-280 Q0,-300 42,-280 L34,-140H-34Z'),o.shirt||'#d9604c',R,-5,3);arm(-1,o.up?2.7+w*.3:-w*A+.12,K);
  lit(ell(0,-330,31,36),K,R,-4,3);if(o.hair!==0)lit(o.long?P('M-36,-322 C-42,-388 42,-388 36,-322 C40,-280 34,-240 26,-226 C6,-240 -14,-240 -28,-228 C-36,-250 -40,-280 -36,-322Z'):P('M-33,-326 C-40,-384 40,-384 33,-326 C34,-300 22,-296 0,-296 C-22,-296 -34,-300 -33,-326Z'),o.hair||'#33201a',R,-4,3);if(o.face){fill(ell(0,-322,25,27),K);[-10,10].forEach(a=>{fill(ell(a,-326,4,o.scared?6:4.5),'#1a1010')});fill(ell(0,-309,o.scared?6:8,o.scared?8:3),'#5a2420')}})}
// ---------- a plain cartoon girl ----------
function girl(x,y,s,t,o={}){at(x,y,s,o.tilt||0,()=>{const K=o.skin||'#e6b48f',KD=o.skinD||'#a86c50',H=o.hair||'#c08a4e',HD=o.hairD||'#74492a',R=o.rim||SUNR,sw=Math.sin(t*2.2)*6;
  if(!o.boy)lit(P(`M-84,-40 C-104,40 ${-100+sw},130 ${-78+sw},186 C-40,160 40,160 ${78+sw},186 C${100+sw},130 104,40 84,-40 C80,-150 -80,-150 -84,-40Z`),H,R,-7,4,HD);
  lit(P('M-26,50H26L30,112H-30Z'),KD,R,-2,0);lit(P('M-40,96 C-120,112 -142,170 -146,300 V1300H146V300 C142,170 120,112 40,96 Q0,136 -40,96Z'),o.top||'#3f8fae',R,-7,5,'#1c4a5e');if(!o.plain)[-60,0,60].forEach(a=>line(P(`M${a},${a?130:150}V620`),mix(o.top||'#3f8fae','#ffffff',.35),8));
  [-72,72].forEach(a=>lit(ell(a,-8,11,17),K,R,-3,2,KD));lit(P('M-70,-22 C-74,30 -44,74 0,78 C44,74 74,30 70,-22 C66,-100 -66,-100 -70,-22Z'),K,R,-6,3,KD);
  const e=o.eye??1,m=o.mouth||0;[-28,28].forEach(a=>{fill(ell(a,-6,15,13*e),'#fff');g.save();g.clip(ell(a,-6,15,13*e));fill(ell(a+(o.look||0)*6,-5+(o.lookY||0)*5,8.5,9),o.iris||'#3f6a52');fill(ell(a+(o.look||0)*6,-5+(o.lookY||0)*5,4.5,5),'#0e1512');fill(ell(a+(o.look||0)*6-3,-9,2.6,2.6),'#fff');g.restore();line(P(`M${a-17},${-8-6*e} Q${a},${-14-9*e} ${a+17},${-8-6*e}`),'#3a2418',5);const b=o.worry||0;line(P(`M${a-17},${-34-(a>0?b*9:0)+(a<0?0:0)-b*2+(a<0?b*5:0)} Q${a},${-44-b*4} ${a+17},${-34-(a<0?b*9:0)-b*2+(a>0?b*5:0)}`),HD,6)});
  line(P('M-3,10 Q9,20 -2,22'),KD,4);if(m>.08){const M=P(`M${-16-m*10},38 Q0,${30-m*6} ${16+m*10},38 Q${18+m*8},${46+m*44} 0,${50+m*42} Q${-18-m*8},${46+m*44} ${-16-m*10},38Z`);fill(M,'#4a1a1c');g.save();g.clip(M);g.fillStyle='#fff';g.fillRect(-30,26,60,14);fill(ell(0,54+m*40,18,14),'#c8605c');g.restore()}else line(P(o.smile?'M-20,40 Q0,58 20,40':'M-13,46 Q0,42 13,46'),'#8a4438',5);
  lit(P('M-78,-10 C-92,-84 -60,-124 0,-126 C60,-124 92,-84 78,-10 C74,-40 62,-62 44,-76 C20,-60 -20,-54 -44,-62 C-62,-52 -74,-36 -78,-10Z'),H,R,-6,4,HD);[[-40,-108,-66,-56],[0,-116,-20,-66],[36,-108,62,-60]].forEach(q=>line(P(`M${q[0]},${q[1]} Q${(q[0]+q[2])/2},${q[1]+16} ${q[2]},${q[3]}`),mix(H,HD,.6),4))})}
function chip(x,y,s,k,z=54){if(k<=0)return;g.save();g.globalAlpha=k;g.font=`${z}px Cap`;g.textAlign='center';const w=g.measureText(s).width/2+38;g.fillStyle='#0b161bd8';g.beginPath();g.roundRect(x-w,y-z*.95,w*2,z*1.5,z*.5);g.fill();g.fillStyle='#fff6df';g.fillText(s,x,y+z*.12);g.restore()}
