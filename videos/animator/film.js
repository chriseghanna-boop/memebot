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
