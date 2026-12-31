// ---------- scenes ----------
function s1(t){const hw=ease(t,.15,.5)*(1-ease(t,3.35,3.7)),z=lerp(1.0,1.13,ease(t,0,4.2));camera(lerp(540,575,ease(t,0,4)),lerp(960,930,ease(t,0,4)),z,()=>{
  sky([[0,'#150a35'],[.4,'#4b1764'],[.72,'#b02f78'],[1,'#ff7f7a']]);stars(t,60,700,'#ffd9ef');
  moon(735,520,205,'#ffe3c4','#f7c2a8','#ff9db0');
  cloud(180+t*9,470,1,'#3a1458aa');cloud(960-t*7,760,.9,'#7a2170aa');cloud(420+t*5,900,.8,'#a83478aa');
  jungle(1130,120,3,'#7d2068');jungle(1190,150,9,'#4a1452',90);
  palm(70,1260,640,70,'#28103c',t*1.2,'#ff7a8a');palm(1010,1270,560,-60,'#28103c',t*1.1+2,'#ff7a8a');palm(900,1260,380,30,'#38144a',t+1);
  house(255,1270,1.12,t);
  water(t,1255,'#2a0f42','#ff8f9a');g.globalAlpha=.35;fill(ell(735,1330,90,7),'#ffe3c4');fill(ell(735,1372,130,7),'#ffe3c4');fill(ell(735,1420,80,6),'#ffe3c4');g.globalAlpha=1;
  lit(P('M-200,1262 Q200,1236 560,1250 T1300,1246 V1306 Q900,1330 540,1312 T-200,1330Z'),'#241038','#ff8a8a',0,7);
  // howl rings
  if(hw>0)for(let i=0;i<4;i++){const p=((t*.9+i*.25)%1);g.globalAlpha=hw*(1-p)*.75;at(760,865,1,-.95,()=>line((()=>{const q=new Path2D();q.arc(0,0,40+p*300,-.55,.55);return q})(),'#fff0d8',9*(1-p)+2))}g.globalAlpha=1;
  dog(620,1262,1.28,{rim:'#ffb08a',head:lerp(0,-.92,hw)+Math.sin(t*16)*.012*hw,mouth:hw*(.8+.2*Math.sin(t*7)),ears:hw,eye:hw<.5?1:0,look:.4,tail:Math.sin(t*3)*.1});
  reeds(1318,46,4,'#1a0b2c','#7d2068',t,90);reeds(1960,40,77,'#12071f','#3a1458',t,330);flies(t,12,'#ffd166',1000,1500)})}
function s2(t){const u=t-3.9,rise=ease(t,5.7,7.75),hit=ease(t,7.95,8.12),fl=hit*(1-ease(t,8.15,8.9)),z=lerp(1.02,1.2,ease(t,4,7.8))+hit*.1+ease(t,8.2,10.3)*.05,sh=fl*14;
 camera(lerp(560,548,rise)+Math.sin(t*70)*sh,lerp(960,905,rise)+Math.cos(t*61)*sh,z,()=>{
  sky([[0,'#04101f'],[.45,'#0a2f45'],[.8,'#126068'],[1,'#2b8f86']]);stars(t,70,800,'#c9fff0');moon(215,430,120,'#d9fff0','#a8dccf','#6fe0cf');
  cloud(300-u*10,640,1,'#0a263acc');cloud(880+u*8,480,.8,'#0c2c40cc');
  jungle(1090,150,21,'#0d4650');jungle(1170,170,33,'#08303d',95);palm(980,1270,720,-90,'#051d2a',t*1.2,'#4fd0c0');palm(40,1270,560,40,'#062432',t+1,'#4fd0c0');
  glow(420,1180,520,'#7fe0d0',.25*rise);
  const gy=1300+(1-rise)*900+Math.sin(t*1.7)*8,go={rim:'#d8fff4',lean:lerp(0,.1,hit),tilt:lerp(.02,.2,ease(t,7.2,8))+(t>8.2?Math.sin(t*31)*.012:0),eye:ease(t,6.9,7.6)*(.85+.4*hit),look:.8,smile:hit,reach:ease(t,7.95,8.8)};ghost(350,gy,1.13,t,go);
  water(t,1265,'#06202c','#7fe8d8');
  lit(P('M-200,1262 Q250,1240 600,1254 T1300,1250 V1316 Q800,1336 500,1318 T-200,1330Z'),'#0a2a30','#6fe0cf',0,7);
  const w=clamp((t-5.7)*3);
  man(645,1266,1.0,{t,rim:'#ffcf7a',bob:Math.sin(t*2.4)*3,eye:1+.38*hit,look:lerp(.7,-1,hit),down:lerp(1,0,hit),tilt:lerp(.06,-.04,hit),arm:.12+Math.sin(t*1.8)*.03+hit*Math.sin(t*40)*.02,swing:Math.sin(t*2.3)*.08});
  if(go.reach>0)ghostArm(350,gy,1.13,t,go);
  const hw=1-ease(t,4.35,4.75);
  at(908,1268,[-1,1],0,()=>dog(0,0,.72,{rim:'#ffcf7a',head:lerp(-.8,.16,1-hw)+w*Math.sin(t*9)*.02,mouth:Math.max(hw*.9,w*.16*Math.abs(Math.sin(t*8))),ears:1,eye:hw>.5?0:1.12+.2*rise,look:.7,tail:-.55*w,shake:w*Math.sin(t*52)*2.2}));
  reeds(1330,44,14,'#051a22','#1a6a68',t,95);reeds(1960,40,97,'#03121a','#0d3f48',t,330);flies(t,9,'#9dffe0',950,1500)});
 if(fl>0){g.globalAlpha=fl*.35;g.fillStyle='#ff3d6e';g.fillRect(0,0,W,H);g.globalAlpha=1}}
function s3(t){const u=t-10.3,z=1.0+u*.022,o=ease(u,.35,.8);camera(540,960,z,()=>{
  sky([[0,'#0d0620'],[.5,'#3a0f4c'],[1,'#a02a6c']]);moon(540,800,430,'#ff9fb4','#f0809e','#ff5f8a');
  palm(20,1500,1000,80,'#1a0a2c',t*1.1);palm(1070,1500,1080,-90,'#1a0a2c',t+2);
  at(540,1560,2.35,0,()=>{lit(P('M-190,60 C-180,-60 -110,-108 -40,-122 H44 C116,-106 186,-60 196,60Z'),'#c9d3d8','#fff',-6,3,'#7f94a6')});
  at(540,1010+Math.sin(t*1.6)*7,2.35,Math.sin(t*.9)*.02+ease(u,1.9,2.3)*.09,()=>ghostHead(t,{rim:'#ffd0dc',hair:300,eye:o*(1+.12*Math.sin(t*6)),smile:ease(u,2.2,2.9),look:0}));
  for(let i=0;i<14;i++){const p=(rnd(i)+t*(.05+.05*rnd(i+9)))%1,x=rnd(i+40)*W+Math.sin(t+i)*60;at(x,p*2100-100,1,t*(rnd(i)-.5)*2+i,()=>{fill(P('M0,-24 C22,-14 20,16 0,26 C-18,14 -20,-14 0,-24Z'),'#fff3e6');fill(P('M0,0 C8,8 6,18 0,26 C-6,18 -8,8 0,0Z'),'#ffd44d')})}
  });
 const d=g.createLinearGradient(0,1180,0,1920);d.addColorStop(0,'#0b041800');d.addColorStop(.45,'#0b0418e6');d.addColorStop(1,'#0b0418');g.fillStyle=d;g.fillRect(0,1180,W,740);
 const a=ease(u,2.25,2.6);g.textAlign='center';if(a>0){g.globalAlpha=a;at(540,1455,lerp(1.25,1,a),0,()=>{g.font='190px Title';g.fillStyle='#fff3e6';g.shadowColor='#ff3d6e';g.shadowBlur=45;g.fillText('Pontianak',0,0);g.shadowBlur=0});
  g.font='50px Cap';g.fillStyle='#ffb3c6';g.fillText('Malaysia',540,1535);
  for(let i=0;i<5;i++){const on=ease(u,2.7+i*.14,2.85+i*.14);at(540+(i-2)*88,1615,lerp(.6,1,on),0,()=>{fill(ell(0,0,30,30),'#3a1c4e');if(on>0){g.globalAlpha=on;glow(0,0,70,'#ff3d6e',.6);fill(ell(0,0,30,30),'#ff5f8a');fill(ell(-8,-6,7,7),'#e0406e');fill(ell(9,8,9,9),'#e0406e')}g.globalAlpha=a})}g.globalAlpha=1}}
// ---------- the rest of the story. L = when each spoken line starts (s) and ends (e) ----------
function sCradle(t){const u=t-L.died.s,k=ease(t,L.angry.s+.9,L.angry.s+1.6);camera(lerp(560,590,ease(u,0,5)),lerp(960,900,ease(u,0,6)),1.02+u*.022,()=>{room(COLD,t);
  windowAt(610,430,330,400,COLD,()=>{g.save();sky([[0,'#0a1a3a'],[1,'#3a5a9a']]);stars(t,60,900,'#fff');moon(800,560,95,'#eaf2ff','#bccbe8','#9fc0ff');g.restore()});
  g.globalAlpha=.13;fill(P('M610,850 L940,850 L760,1700 L180,1700Z'),'#bcd0ff');g.globalAlpha=1;
  ghost(785,1300,.98,t,{rim:'#cfe0ff',lean:-.03,tilt:lerp(-.16,.1,k),eye:k*1.1,look:-1,smile:0,reach:0});
  at(330,200,1,Math.sin(t*1.5)*.075,()=>{line(P('M0,0 L-120,640M0,0 L120,640'),'#5a4a90',9);fill(P('M-120,640 Q0,600 120,640 Q0,690 -120,640Z'),'#0c0720');lit(P('M-124,634 C-170,860 -70,930 0,930 C70,930 170,860 124,634 Q0,716 -124,634Z'),'#c85a78','#ffc0d0',-7,5,'#8c3458');line(P('M-70,700 Q-60,830 -20,900M70,700 Q60,830 20,900M0,700V912'),'#a84664',5);fill(ell(0,0,16,16),'#8d7be0')});
  flash(k*(1-ease(t,L.angry.s+1.6,L.angry.s+2.4))*.18)})}
function sFlowers(t){const u=t-L.smell.s,k=ease(t,L.rotten.s+.3,L.rotten.s+1.4),m=(a,b)=>mix(a,b,k);camera(540,lerp(960,925,ease(u,0,7)),1+u*.018,()=>{
  sky([[0,m('#1c0d40','#0d1408')],[.5,m('#5a2478','#2c3a12')],[1,m('#ff9a9a','#8a8a2a')]]);stars(t,50,700,m('#ffe6f2','#c8d080'));moon(800,420,120,m('#fff0e0','#d8d890'),m('#ffd0c0','#a8a860'),m('#ffb0c0','#a0b040'));cloud(250+u*10,560,1.1,m('#4a1f6a','#222c10')+'cc');
  jungle(1110,110,51,m('#7a2f78','#34401a'));palm(960,1270,700,-70,m('#2b1244','#141a0a'),t,m('#ff9fb4','#a8b050'));palm(110,1270,520,30,m('#331650','#1a220c'),t+2);house(860,1268,.62,t);
  lit(P('M-300,1258 Q300,1244 700,1256 T1400,1250 V2300 H-300Z'),m('#35184e','#1c230c'),m('#ffa0a8','#a8b050'),0,8);fill(P('M250,1262 C300,1500 100,1700 -100,2000 H1100 C900,1700 640,1500 560,1262Z'),m('#4a2560','#2a3212'));
  petals(t,26,k);
  man(420,1300,1.32,{t,rim:m('#ffcf9a','#d0d870'),bob:Math.sin(t*2)*4-ease(u,.3,1.2)*8*(1-k),eye:lerp(lerp(1,.25,ease(u,.5,1)*(1-ease(t,L.sweet.s+1.6,L.sweet.s+2))),1.35,k),look:lerp(.6,-.6,k),down:0,tilt:lerp(-.1*ease(u,.3,1),.12,k),arm:.05+Math.sin(t*1.8)*.03,swing:Math.sin(t*2)*.08});
  petals(t*1.15+3,9,k,200);
  if(k>.3)for(let i=0;i<14;i++){const x=560+Math.sin(t*(3+rnd(i)*4)+i)*250*rnd(i+3)+Math.sin(t*17+i)*9,y=850+Math.cos(t*(2.6+rnd(i+5)*4)+i*2)*230*rnd(i+8);g.globalAlpha=k;fill(ell(x,y,6,5),'#0b0d04');g.globalAlpha=.4*k;fill(ell(x-5,y-6,7,3,.6+Math.sin(t*60)*.5),'#dfe6b0');fill(ell(x+5,y-6,7,3,-.6),'#dfe6b0');g.globalAlpha=1}})}
function sCry(t){const u=t-L.baby.s,D=L.dont.s-.03;if(t>=D){const v=t-D,p=ease(v,0,.13);g.fillStyle='#07040f';g.fillRect(0,0,W,H);glow(540,850,1000,'#ff3d6e',.32);const sh=20*(1-ease(v,.1,.7));at(540+Math.sin(t*71)*sh,880+Math.cos(t*63)*sh,lerp(1.4,3.7,p)+v*.14,Math.sin(t*2)*.03,()=>ghostHead(t,{rim:'#ff9fb8',hair:330,eye:1.15,smile:1.15,look:0}));flash((1-ease(v,0,.35))*.55);return}
  camera(lerp(540,600,ease(u,0,4.5)),940,1.02+u*.03,()=>{sky([[0,'#030a14'],[.6,'#08202c'],[1,'#0f3a40']]);stars(t,30,500,'#c9fff0');jungle(860,190,61,'#0a2a34',110);jungle(1000,230,71,'#061c26',130);
   palm(1030,1300,860,-60,'#041420',t,'#1f6a68');glow(790,1040,520,'#01050a');glow(790,1040,460,'#01050a');glow(790,1040,400,'#01050a');
   for(let i=0;i<4;i++){const p=(t*.8+i/4)%1;g.globalAlpha=(1-p)*.5*(1-ease(t,L.help.s,L.help.s+.4));at(770,1010,1,Math.PI,()=>line((()=>{const q=new Path2D();q.arc(0,0,60+p*330,-.6,.6);return q})(),'#bff0e6',9*(1-p)+2))}g.globalAlpha=1;
   const bl=Math.abs((t-L.help.s-.9)*9)<1?.1:1;redEye(790,900,1.25,ease(t,L.help.s-.1,L.help.s+.35)*bl,t);
   [[620,1290,-2.2],[960,1290,-.9],[700,1310,-1.9],[890,1310,-1.2],[1040,1200,-2.6],[560,1330,-1.2]].forEach((q,i)=>at(q[0],q[1],1.15,q[2]+Math.sin(t*1.3+i)*.03,()=>{lit(P('M0,0 C60,-70 220,-80 340,10 C220,60 80,50 0,0Z'),'#0a3a40','#1f6a68',0,5);line(P('M0,0 Q170,-20 330,10'),'#1f6a68',4)}));
   lit(P('M-300,1266 Q300,1250 700,1262 T1400,1256 V2300 H-300Z'),'#071c22','#3fa89a',0,7);
   man(270+ease(t,L.help.s,L.dont.s)*70,1290,1.05,{t,rim:'#ffcf7a',bob:Math.sin(t*2.4)*3+Math.abs(Math.sin(t*6))*-6*ease(t,L.help.s,L.help.s+.2),eye:1.2,look:1,down:-.3,tilt:.05,arm:-.18+Math.sin(t*1.8)*.03,swing:Math.sin(t*2.3)*.1});
   reeds(1330,40,24,'#04141a','#125048',t,110);reeds(1960,40,87,'#020c12','#0d3f48',t,330)})}
function sDay(t){const u=t-L.day.s;camera(lerp(520,560,ease(u,0,3.6)),lerp(960,930,ease(u,0,3)),1+u*.03,()=>{
  sky([[0,'#2fb6c8'],[.6,'#a6e6c8'],[1,'#fff0b0']]);glow(820,330,420,'#fff3a0',.9);fill(ell(820,330,105,105),'#fff8d0');cloud(260+u*14,360,1.1,'#ffffffcc');cloud(760+u*9,620,.8,'#ffffffaa');
  jungle(1100,120,81,'#6cc47a');jungle(1180,130,83,'#4aa862',90);banana(130,1270,640,t,BDAY,1);banana(960,1270,700,t+2,BDAY,5);
  const k=ease(t,L.day.s+1.5,L.day.s+2.4);  // fingers come round the trunk
  ghost(lerp(540,660,k),1300,.82,t,{rim:'#eafff2',lean:lerp(0,.05,k),tilt:lerp(0,.1,k),eye:ease(t,L.day.s+2.3,L.day.s+2.6)*1.1,smile:ease(t,L.day.s+2.5,L.day.s+3)*.7,look:-.6,reach:0});
  banana(545,1275,820,t+1,BDAY,9);
  for(let i=0;i<4;i++){const f=clamp(k*1.6-i*.15),len=[52,66,62,48][i],y=1010+i*25,x=586-len*f+Math.sin(t*4+i)*2;if(f>.05){fill(P(`M${x+6},${y-7} L${x-24},${y+3} L${x+6},${y+8}Z`),'#fff');lit(P(`M592,${y-11} H${x+8} q-14,11 0,22 H592Z`),'#8fb3a4','#eafff2',-2,3,'#5a7f78')}}
  lit(P('M-300,1262 Q300,1246 700,1258 T1400,1252 V2300 H-300Z'),'#3f9a4e','#d8f58a',0,9);reeds(1330,50,34,'#2f8044','#a8e070',t,95);reeds(1960,44,17,'#1f6a3c','#5ab858',t,330)})}
function sUp(t){const u=t-L.up.s,q=L.up.e-1.0,k=ease(t,q-.9,q+.5),e=ease(t,q+.1,q+.35);camera(lerp(540,550,k),lerp(985,860,k),lerp(1.12,1.0,k)+ease(t,q+.4,q+2.5)*.08,()=>{
  sky([[0,'#04101f'],[.5,'#0a2f45'],[1,'#1a6a70']]);stars(t,60,900,'#c9fff0');moon(170,380,100,'#d9fff0','#a8dccf','#6fe0cf');jungle(1110,130,81,'#0d4650');
  banana(110,1270,700,t,BNIGHT,1);banana(985,1270,760,t+2,BNIGHT,5);
  at(725,lerp(150,560,k),1.25,Math.sin(t*1.3)*.05-.08,()=>ghostHead(t,{rim:'#d8fff4',hair:lerp(300,330,k),eye:e*1.1,smile:ease(t,q+.5,q+.9),look:-.5}));
  banana(470,1275,880,t+1,BNIGHT,9);
  lit(P('M-300,1262 Q300,1246 700,1258 T1400,1252 V2300 H-300Z'),'#072a30','#6fe0cf',0,8);
  const x=lerp(100,520,ease(u,0,q-L.up.s+.2)),mv=1-ease(t,q-.1,q+.2);
  man(x,1290,1.02,{t,rim:'#ffcf7a',bob:-Math.abs(Math.sin(t*7))*9*mv,eye:lerp(1.05,1.4,e),look:lerp(.8,.5,e),down:lerp(.3,-1.6,e),tilt:-.12*e,arm:.1,swing:Math.sin(t*3)*.12});
  reeds(1330,44,34,'#051a22','#1a6a68',t,95);reeds(1960,40,17,'#03121a','#0d3f48',t,330)})}
function sRoad(t){const u=t-L.woman.s,h=L.until.s+.55,p=ease(t,h-.18,h+.16),hit=ease(t,h,h+.12),sh=14*hit*(1-ease(t,h+.1,h+.8));camera(540+Math.sin(t*70)*sh,lerp(1000,880,ease(u,0,6))+Math.cos(t*63)*sh,lerp(1,1.3,ease(u,0,h-L.woman.s))+hit*.12,()=>{
  sky([[0,'#0b0826'],[.5,'#2a1458'],[1,'#a83a86']]);stars(t,70,800,'#ffe6f8');moon(540,640,230,'#ffeedd','#f2cdbf','#ff9fc0');cloud(220+u*9,520,1,'#241048cc');cloud(900-u*8,760,.9,'#4a1c68cc');
  jungle(1080,110,91,'#4a1a64');[[60,820,60],[1030,860,-70],[230,560,30],[860,540,-30]].forEach((a,i)=>palm(a[0],1230-(i>1?40:0),a[1],a[2],i>1?'#2c1048':'#180a30',t+i,i>1?0:'#ff8fb4'));
  lit(P('M-300,1180 H1400 V2300 H-300Z'),'#1a0c34','#ff8fb4',0,6);fill(P('M500,1180 H580 L1250,2300 H-170Z'),'#33205a');[0,1,2,3,4].forEach(i=>{const y=1200+i*i*38+((u*0)|0);fill(P(`M${540-4-i*4},${y} h${8+i*8} l${i*2},${18+i*16} h${-8-i*12}Z`),'#8d6fc0')});
  glow(540,1500,700,'#ffcf8a',.25);petals(t,12,0,70);const sx=Math.cos(p*Math.PI);
  g.save();g.globalAlpha=.4;fill(ell(540,1322,190,22),'#0b0418');g.restore();
  if(p<.5)at(540,1320,[Math.max(sx,.03),1],0,()=>woman(0,0,1.16,{back:1,rim:'#ffe0ec',t,lean:Math.sin(t*1.2)*.012}));
  else{glow(540,800,600,'#ff3d6e',.35);at(540,1300,[Math.max(-sx,.03),1],0,()=>ghost(0,0,.98,t,{rim:'#ffd0e0',lean:0,tilt:.14*hit+Math.sin(t*33)*.01,eye:1.2,look:0,smile:hit,reach:0}))}
  flash((hit-ease(t,h+.12,h+.55))*.4)})}
function sNail(t){const u=t-L.iron.s;if(t<L.neck.s-.12){camera(540,960,1+u*.03,()=>{sky([[0,'#0c0a22'],[.6,'#2a2350'],[1,'#4a3a78']]);g.fillStyle='#14102e';g.fillRect(-300,1330,1700,1300);rays(540,800,'#c8d4ff',t);glow(540,800,560,'#9fb4ff',.55);
   at(540,lerp(300,600,ease(u,0,.7))+Math.sin(t*1.8)*12,1.75,.18+Math.sin(t*1.1)*.1,()=>{nail();const p=(t*.55)%1;g.save();g.clip(P('M-13,0 L-9,250 L0,292 L9,250 L13,0Z'));g.globalAlpha=.9;fill(P(`M-30,${p*420-90} l60,-40 v34 l-60,40Z`),'#fff');g.restore()});
   for(let i=0;i<16;i++){const a=(t*.12+rnd(i))%1;g.globalAlpha=(1-a)*.8;fill(ell(rnd(i+20)*W,1250-a*900,3+rnd(i)*4,3+rnd(i)*4),'#dfe6ff')}g.globalAlpha=1});return}
  const h=L.neck.s+.75,inn=ease(t,h-.14,h),k=ease(t,h+.25,h+1.5),sh=16*inn*(1-ease(t,h,h+.5));camera(540+Math.sin(t*75)*sh,960+Math.cos(t*66)*sh,1+(t-L.neck.s)*.025,()=>{sky([[0,mix('#0a1a26','#4a1c30',k)],[1,mix('#1f6a70','#d9705a',k)]]);rays(540,900,mix('#6fe0cf','#ffd9a0',k),t);
   at(540,900,1.15,0,()=>{neckView(k,t);at(lerp(420,96,inn),lerp(-130,196,inn),.95,.95,()=>{g.save();g.beginPath();g.rect(-80,-60,160,60+lerp(360,78,inn));g.clip();nail();g.restore()})});
   if(t>h)for(let i=0;i<10;i++){const p=ease(t,h,h+.5);at(565,1165,1,i*TAU/10,()=>{g.globalAlpha=1-p;line(P(`M0,${-60-p*160} V${-110-p*300}`),'#fff6d0',12)})}g.globalAlpha=1;flash((inn-ease(t,h,h+.4))*.6,'#fff0c8')})}
function table(){lit(P('M130,1085 H950 L985,1125 H95Z'),'#a85c3a','#ffcf8a',0,8);lit(P('M95,1125H985V1152H95Z'),'#7a3c2c','#ffbf7a',0,4);[150,900].forEach(x=>lit(P(`M${x},1152h34v170h-34Z`),'#6a3226','#ffbf7a',-5,0))}
function bowl(x,y,c,t){lit(P(`M${x-52},${y-34} h104 q-6,40 -34,46 h-36 q-28,-6 -34,-46Z`),c,'#ffe6c0',-4,3);fill(ell(x,y-34,50,11),'#fff3dc');g.globalAlpha=.4;[-14,14].forEach((a,i)=>line(P(`M${x+a},${y-54} q${14*Math.sin(t*2+i)},-26 0,-50 q${-14*Math.sin(t*2+i)},-22 0,-44`),'#fff',6));g.globalAlpha=1}
function sWife(t){const u=t-L.human.s,yr=ease(t,L.wife.e-1.2,L.wife.e+.4);camera(540,lerp(960,940,ease(u,0,5)),1.02+u*.014,()=>{room(WARM,t);
  windowAt(385,400,310,330,WARM,()=>{const n=u*.35+yr*5,p=n%1,day=.5+.5*Math.cos(n*TAU);sky([[0,mix('#1a1440','#5ac8d8',day)],[1,mix('#5a3a80','#ffe0a0',day)]]);fill(ell(385+((p*1.4+.45)%1.4)*310-60,470+Math.pow(((p*1.4+.45)%1.4-.7),2)*220,38,38),mix('#f4f0ff','#fff3a0',day))});
  line(P('M540,214V270'),'#4a2028',7);glow(540,310,640,'#ffc861',.55+.05*Math.sin(t*7));lit(P('M490,330 L515,268 H565 L590,330Z'),'#d6453e','#ffe0a0',-4,4);fill(ell(540,334,38,10),'#fff3c0');
  man(265,1300,1.22,{t,free:1,rim:'#ffdf9a',bob:Math.sin(t*3)*4,eye:.95,look:.9,down:.1,tilt:Math.sin(t*1.7)*.04,arm:.42,swing:0});
  woman(800,1318,1.1,{t,rim:'#ffe6b0',dress:'#d9546e',dress2:'#9c2f50',look:-.8,smile:1,blink:(t%2.3)<.13,tilt:-.05+Math.sin(t*1.3)*.025,bob:Math.sin(t*1.6)*3});
  table();bowl(400,1092,'#3a7a8a',t);bowl(655,1092,'#e8a23a',t+1);lit(P('M500,1086 h84 l-10,-46 h-64Z'),'#5a9a5a','#d8f58a',-3,3);
  dog(480,1330,.72,{rim:'#ffcf8a',head:-.12+Math.sin(t*20)*.012,mouth:.12,ears:1,eye:1.15,look:.9,tail:-.5,shake:Math.sin(t*45)*1.2});})}
function sPull(t){const u=t-L.pull.s,h=L.pull.e-.35,o=ease(t,L.pull.s+.5,h),k=1-ease(t,h-.2,h+.5),dark=ease(t,h+.45,h+.62);camera(540,960,1.03+u*.03,()=>{sky([[0,mix('#0a1a26','#4a1c30',k)],[1,mix('#1f6a70','#d9705a',k)]]);
   at(540,900,1.15,0,()=>{neckView(k,t);const fx=lerp(96,430,o*o),fy=lerp(196,-110,o*o);
    at(fx,fy,.95,.95,()=>{g.save();g.beginPath();g.rect(-80,-60,160,60+lerp(78,360,clamp(o*o*1.6)));g.clip();nail();g.restore()});
    const a=ease(u,0,.5);at(fx+lerp(420,24,a),fy+lerp(-300,-16,a),1.5,.95,()=>{lit(P('M-44,-330 H44 L36,-70 H-36Z'),'#3a7a8a','#bfeaf0',-6,0,'#235868');lit(P('M-36,-80 C-46,-30 -34,16 -14,18 C-2,6 2,6 14,18 C36,14 46,-30 36,-80Z'),'#b87443','#ffd9a0',-4,3,'#8d5330')})})});
  if(dark>0){g.globalAlpha=dark;g.fillStyle='#040209';g.fillRect(0,0,W,H);g.globalAlpha=1;redEye(540,860,3.4,ease(t,h+.8,h+1.02),t)}}
function sStranger(t){const u=t-L.stranger.s;camera(540,960,1+u*.022,()=>{sky([[0,'#120a30'],[.6,'#4a1a5a'],[1,'#c04a6a']]);stars(t,40,600,'#ffe6f8');moon(200,360,90,'#ffeedd','#f2cdbf','#ff9fc0');jungle(1000,140,95,'#3a1450');
  line(P('M-100,330 Q300,560 620,430 T1250,360'),'#1a0a2c',6);[[90,425],[330,498],[600,438],[860,390],[1040,378]].forEach((q,i)=>{const s=Math.sin(t*1.4+i)*.06;at(q[0],q[1],1,s,()=>{glow(0,60,190,i%2?'#ffb347':'#ff6f7a',.6);lit(P('M-34,18 Q-52,62 -30,104 H30 Q52,62 34,18Z'),i%2?'#ffb84a':'#f0586a','#fff0c0',-5,4);fill(P('M-20,8h40v12h-40ZM-18,102h36v10h-36Z'),'#3a1430')})});
  const l=ease(t,L.stranger.s+1.9,L.stranger.s+2.6);
  woman(540,1960,2.35,{t,rim:'#ffd9c0',dress:'#2f7f86',dress2:'#1d5560',scarf:1,oneArm:1,smile:1,look:lerp(-.6,0,l),tilt:Math.sin(t*1.1)*.03+l*.07,bob:Math.sin(t*1.5)*2,blink:Math.abs(t-L.stranger.s-1.5)<.08,iris:mix('#2a1420','#c4002f',ease(t,L.stranger.e-.6,L.stranger.e))});
  // her hand goes up to the back of her neck
  const hu=ease(t,L.stranger.e-2.2,L.stranger.e-1.4);if(hu>0)at(lerp(1250,742,hu),lerp(2150,1190,hu),2.2,lerp(.5,-.5,hu),()=>{lit(P('M-34,40 C-30,150 -10,260 10,330 H90 C70,220 50,120 34,40Z'),'#2f7f86','#bfeaf0',-4,3,'#1d5560');lit(P('M-24,48 L-30,-4 Q-34,-44 -14,-50 Q0,-54 12,-46 Q34,-34 26,4 L28,48Z'),'#c98455','#ffd9a0',-4,3,'#a3633c')})})}
function sEnd(t){const u=t-L.listen.s,k=ease(t,L.q2.s-.1,L.q2.s+.5);camera(lerp(540,650,ease(u,0,5.5)),lerp(960,800,ease(u,0,5.5)),1+ease(u,0,5.5)*.42,()=>{sky([[0,'#030712'],[.6,'#0a2432'],[1,'#12505a']]);stars(t,40,600,'#c9fff0');jungle(980,240,101,'#07222c',130);palm(120,1400,1000,60,'#04141e',t,'#2a7a78');
  redEye(372,600,1.35,ease(t,L.q2.s+.35,L.q2.s+.6),t);
  glow(640,1100,620,'#ffb347',.22);lit(P('M-300,1330 Q300,1310 700,1324 T1400,1316 V2300 H-300Z'),'#071c22','#3fa89a',0,8);
  dog(520,1340,2.35,{rim:'#ffcf9a',head:lerp(-.1,.1,k)+Math.sin(t*9)*.012,mouth:.13*Math.abs(Math.sin(t*8)),ears:lerp(.2,1,ease(t,L.q1.s,L.q2.s)),eye:lerp(1.02,1.3,k),look:lerp(.6,-.5,k),glint:ease(t,L.q2.s+.4,L.q2.s+.7),tail:-.5,shake:k*Math.sin(t*52)*3});
  reeds(1400,40,44,'#04141a','#125048',t,120)})}
function cuts(){const s=k=>L[k].s-.3;
 return [[0,t=>s1(warp(t,[[L.howl.s,.7],[L.stop.s,4.1]]))],[L.stop.s-.2,t=>s2(warp(t,[[L.stop.s,4.1],[L.whine.s,5.95],[L.behind.s,7.95],[L.behind.e,9.43]]))],[s('call'),t=>s3(warp(t,[[L.call.s,10.6],[L.name.s,12.6]])),{dip:.07}],
 [s('died'),sCradle,{dip:.2}],[s('smell'),sFlowers],[s('baby'),sCry],[s('day'),sDay,{vig:.35}],[L.up.s-.15,sUp],[s('woman'),sRoad],[s('iron'),sNail],[s('human'),sWife],[s('pull'),sPull],[s('stranger'),sStranger],[L.listen.s-.2,sEnd]]}
