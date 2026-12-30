// The film. Every shot is a function of time (t), its own start (a) and end (b).
let WT={};const Wd=(id,n=0,d=0)=>((WT[id]&&WT[id][n])??L[id].s)+d;
{const r0=window.render;let got=0;window.setup=(lines,end)=>{END=end;lines.forEach(l=>L[l.id]=l);window.LN=lines.map(l=>l.id);CUT=cuts()};
 window.render=(t,w)=>{if(!got){got=1;w.forEach(q=>(WT[LN[q.line]]=WT[LN[q.line]]||[]).push(q.s));CUT=cuts()}r0(t,w)}}
vignette=()=>{};
const UU=(t,a,b)=>clamp((t-a)/(b-a)),E1=(k,p=2.4)=>1-Math.pow(1-clamp(k),p),EI=(k,p=2.4)=>Math.pow(clamp(k),p),E3=k=>{k=clamp(k);return k*k*(3-2*k)},M3=(a,b,k)=>a.map((q,i)=>lerp(q,b[i],k)),pulse=(t,a,d)=>t<a?0:Math.exp(-(t-a)/d);
// a value along a list of [time, value] points, eased
const KF=(t,P)=>{if(t<=P[0][0])return P[0][1];for(let i=1;i<P.length;i++)if(t<P[i][0]){const k=(P[i][2]||E3)(UU(t,P[i-1][0],P[i][0])),a=P[i-1][1],b=P[i][1];return Array.isArray(a)?M3(a,b,k):lerp(a,b,k)}return P[P.length-1][1]};
const say=(id,t)=>{const w=WT[id]||[];for(let n=0;n<w.length;n++){const s=w[n],e=Math.min(w[n+1]??L[id].e,s+.55);if(t>=s&&t<e-.03)return .35+.65*Math.abs(Math.sin((t-s)*15+n))}return 0};
// ---------- bits that fly ----------
const dust=(n,x,y,z,r,q,o={})=>{if(q<=0)return;for(let i=0;i<n;i++){const a=rnd(i+(o.s||0))*TAU,sp=(.3+.7*rnd(i+7+(o.s||0)))*r,k=E1(Math.min(1,q/(o.d||1.2)),2);FX.pf.put(x+Math.cos(a)*sp*k,y+(o.up||.3)*r*k*rnd(i+3)-(o.g||0)*q*q,z+Math.sin(a)*sp*k*(o.zz??1),(o.sz||.35)*r*(.5+k*(.6+.6*rnd(i+5))),o.c||[1.0,.86,.66],(o.a||.6)*Math.min(1,q*14)*Math.exp(-q*(o.f||1.7)),i+(o.s||0))}};
const bits=(P,n,x,y,z,sp,q,sz,cols,o={})=>{if(q<=0)return;for(let i=0;i<n;i++){const s=i+(o.s||0),a=rnd(s)*TAU,e=rnd(s+5),vx=Math.cos(a)*sp*(.3+e)+(o.vx||0),vz=Math.sin(a)*sp*(.3+rnd(s+6))+(o.vz||0),vy=sp*(o.vy||1)*(.4+rnd(s+8)),yy=y+vy*q-(o.g||9)*q*q;if(yy<(o.fl??0)&&!o.stay)continue;const z2=sz*(.4+1.1*Math.pow(rnd(s+9),2)),fl=Math.max(o.fl??0,yy),sp2=fl>yy?.3:1;P.put(x+vx*q,fl,z+vz*q,z2*(o.lx||1),z2*(o.ly||1),z2,q*(4+6*rnd(s))*sp2+s,q*5*rnd(s+1)*sp2,s,cols[s%cols.length])}};
const RKC=['#c9b48c','#b39a72','#e0cfa8','#8f8a92'],SEC=['#6d7484','#8b8f9c','#565e70','#7d6a7a'];
// spray: water thrown up at a place
const spray=(n,x,y,z,r,h,q,o={})=>{if(q<=0)return;for(let i=0;i<n;i++){const s=i+(o.s||0),a=rnd(s)*TAU,e=.3+.7*rnd(s+2),vy=h*(.6+.8*rnd(s+3)),yy=y+vy*q*1.6-(o.g||14)*q*q;if(yy<y-3)continue;FX.pf.put(x+Math.cos(a)*r*e*(.35+q*.9),yy,z+Math.sin(a)*r*e*(.35+q*.9),(o.sz||.16)*h*(.5+q*.8)*(.6+.8*rnd(s+4)),o.c||[1.05,1.02,1.0],(o.a||.55)*Math.min(1,q*10)*Math.exp(-q*(o.f||.9)),s)}};
// golden light that runs from one place into another: u = how much of it has arrived
const flow=(t,A,B,u,o={})=>{const n=o.n||60,sz=o.sz||.16;if(u<=0)return;for(let i=0;i<n;i++){const st=rnd(i)*.62,k=clamp((u*1.62-st)/.62);if(k<=0||k>=1)continue;const e=E3(k),w=(1-Math.abs(2*k-1))*(o.w||1.2),a=k*7+i*2.4+t*.8;GLW.put(lerp(A[0],B[0],e)+Math.cos(a)*w*(.4+.6*rnd(i+3)),lerp(A[1],B[1],e)+(o.up||1.2)*Math.sin(k*PI)+Math.sin(a)*w*.5,lerp(A[2],B[2],e)+Math.sin(a*.9)*w*(.4+.6*rnd(i+5)),sz*(.6+1.2*rnd(i+7)),GOLDC,(o.k||.9)*Math.min(1,k*8,(1-k)*8))}};
const motes=(t,x,y,z,R,n,k=.35,sz=.05,c=GOLDC)=>{for(let i=0;i<n;i++)GLW.put(x+(rnd(i)-.5)*2*R+Math.sin(t*.5+i)*.4,y+((rnd(i+2)+t*.04*(.5+rnd(i)))%1)*R*1.1,z+(rnd(i+4)-.5)*2*R,sz*(.5+rnd(i+6)),c,k*(.4+.6*Math.sin(t*2+i*1.7)**2))};
// ---------- things that repeat ----------
const HT=(x,z)=>G0+CT.hill(x,z);
const mob=(k,L)=>{const C=CW[k],G=C.map(()=>[]);L.forEach((p,i)=>{G[(p[7]??i)%C.length].push([p[0],p[1]??HT(p[0],p[2]),p[2],p[3]||0,p[4]||1,p[5]||0,p[6]||0])});C.forEach((c,i)=>G[i].length?c.set(SN,G[i]):c.hide())};
// people running: [x,z,ry,speed]; they bob and move along where they face
const runners=(t,k,L,s=1)=>mob(k,L.map(([x,z,ry,v=7,sz=1],i)=>{const d=v*t,X=x+Math.sin(ry)*d,Z=z+Math.cos(ry)*d;return[X,(SN===CT?HT(X,Z):0)+.13*Math.abs(Math.sin(t*9+i*1.3)),Z,ry+.06*Math.sin(t*9+i),sz*s,.06,.05*Math.sin(t*9+i*2)]}));
const hen=(x,y,z,ry,t,w=0,s=.9)=>{const h=prop('hen',x,y+(w?.05*Math.abs(Math.sin(t*10)):0),z,ry,s);h.hd.position.z=.34+(w?.07*Math.sin(t*10):0);h.hd.rotation.set(0,0,0);h.lg.forEach((l,i)=>l.rotation.x=w?.6*Math.sin(t*10+i*PI):0);return h};
const G=(t,T)=>titan(SN,t,T);
const candles=(o,t,k=1,sc=1,out)=>o.cn.map((c,i)=>{if(out&&out(i))return null;const p=o.localToWorld(c.clone()),f=1+.12*Math.sin(t*13+i*2)+.08*Math.sin(t*23+i);FX.fl.put(p.x,p.y-.02*sc,p.z,.13*sc*f,.34*sc*f,.85*k,.04*Math.sin(t*6+i),i);GLW.put(p.x,p.y+.12*sc,p.z,.34*sc,[2.2,1.1,.35],.45*k*f);return p});
const A={};
// how he leans over the wall in the first shots
const OVER=(t,o={})=>({x:2,y:-7,z:-33,lean:.46,turn:0,head:[-.30,.05,0],ang:.35,jaw:0,flow:.9,wet:.5,R:{at:[-13,34,-1],dir:[.22,-.45,1],palm:[.05,-1,-.45],curl:.12,th:.1,sp:1.2,pole:[-1,.3,-.2]},L:{at:[27,19.5,-1],dir:[-.25,-.12,1],palm:[0,-1,0],curl:1,th:1,pole:[1,.4,-.2]},...o});
// ---------- the opening ----------
Object.assign(A,{
 // out of his eye, over the wall, into the square
 eye(t,a,b){begin('city',t);const k=UU(t,a,a+1.25),r=E3(UU(t,a+.95,a+1.5))*(1-.25*UU(t,b-.4,b)),u=UU(t,a,b);const T=OVER(t,{look:[0,8,46],jaw:r,ang:lerp(-.1,.55,r),lid:.02+.1*(1-r),noblink:1,pup:KF(t,[[a,1.5],[a+.7,1.0]]),R:{at:M3([-16,40,-4],[-11,29,9],E3(UU(t,a+.7,b))),dir:[.2,-.55,1],palm:[.05,-1,-.35],curl:.14+.05*Math.sin(t*3),th:.1,sp:1.3,pole:[-1,.4,-.2]}});const q=G(t,T);
  const e=q.ey[1],E=wp(e.g,0,0,.262),F=v(0,0,1).applyQuaternion(e.e.getWorldQuaternion(new THREE.Quaternion())),ex=E3(Math.pow(k,1.25)),P0=E.clone().addScaledVector(F,3.1),P1=v(3.2,5.6,45),P=P0.lerp(P1,ex),To=E.clone().lerp(v(.5,28.5,-14),E3(UU(t,a+.35,a+1.35)));P.y+=Math.sin(ex*PI)*3;
  rocks(CT,{no:[8]});runners(t-a,'tr',[...Array(26)].map((_,i)=>[(rnd(i)-.5)*40,9+26*rnd(i+4),(rnd(i+7)-.5)*.7,6+2*rnd(i+2)]));runners(t-a,'run',[[-6,14,.1,6],[8,10,-.1,6.5],[13,20,-.3,6]]);gulls(t,0,62,-20,46,12,1.3);blossom(t,0,G0,44,13,60,.20,2.2);
  if(r>.1)for(let i=0;i<26;i++){const p=((t*1.1+i/26)%1),m=wp(TI.jaw,0,-.3,.9);FX.pf.put(m.x+(rnd(i)-.5)*22*p,m.y-6*p+8*(rnd(i+3)-.5)*p,m.z+46*p,2+8*p,[1,.94,.86],.055*r*Math.sin(p*PI),i)}
  finish(t,{mood:'gold',fill:1.5,fillP:[-20,40,70],posts:[[2,-40,20,1]]},{from:P.toArray(),to:To.toArray(),fov:KF(t,[[a,46],[a+1.2,62],[b,58]]),shake:.7*r,ap:0,roll:.03*Math.sin(t*1.3)*ex})},
 // the birthday boy, not impressed
 boy(t,a,b){begin('city',t);const u=UU(t,a,b);G(t,OVER(t,{x:5,y:-4,z:-26,look:[0,5,46],jaw:.65+.1*Math.sin(t*9),ang:.45,noblink:1,R:{at:[-6,27,8],dir:[.15,-.6,1],palm:[.05,-1,-.3],curl:.12,th:.1,sp:1.3,pole:[-1,.4,-.2]}}));rocks(CT,{no:[8]});
  const z=put('zeno',.05,G0,42,0,{face:'plain',talk:say('hook',t),head:[-.04,.05*Math.sin(t*2),.05],aL:[.95,-.18,0,.75],aR:[.95,-.18,0,.75],look:[0,0]},t);const c=prop('cake',.05,G0+.62,42.85,t*.1,.40);candles(c,t,1,.40);grab(z,'aL',[-.50,G0+.64,42.7]);grab(z,'aR',[.60,G0+.64,42.7]);
  runners(t-a,'tr',[...Array(16)].map((_,i)=>[(i%2?1:-1)*(3.5+9*rnd(i)),18+22*rnd(i+4),(i%2?1:-1)*.12,8+2*rnd(i+2)]));blossom(t,0,G0,42,6,40,.11,2);
  finish(t,{mood:'gold',fill:1.6,kd:[-.75,.55,.6],ki:3.6,sz:34,sc:[0,G0,38],pts:[[0,G0+2,43.6,'#ff9a48',5,7]]},{from:[lerp(.7,.4,u),G0+1.62,lerp(46.9,46.0,u)],to:[.1,G0+2.45,40],fov:60,shake:.03,ap:.22,focusAt:[0,G0+1.7,42.3],sat:1.2})},
 // a rock as big as a house, into the empty square
 slam(t,a,b){const h=Wd('hook',14,.10),q=t-h,f=EI(UU(t,h-.75,h),2);begin('city',t);rocks(CT,{no:[8]});const r=RKS[8];CT.add(r);r.visible=true;r.rock.visible=true;r.toy.visible=false;r.position.set(0,lerp(95,G0+.2,f),lerp(-34,26,f));r.rotation.set(.45+(1-f)*3.5,.25,.12+(1-f)*1.2,'YXZ');if(q>0)r.position.y+=.35*Math.exp(-q*7)*Math.sin(q*40);
  G(t,OVER(t,{x:3,look:[0,20,20],jaw:.25,ang:.1,R:{at:M3([-10,46,6],[-9,30,12],E3(UU(t,h-.9,h-.2))),dir:[.1,-.2,1],palm:[0,-.7,.7],curl:.06,th:.05,sp:1.5,pole:[-1,.4,-.2]}}));
  const hx=5.4,hz=35.5,wk=UU(t,h+.55,b);hen(lerp(hx,hx+3.3,wk*(t>h+.55?1:0)),G0+(q>0?1.2*Math.max(0,q*3.2-q*q*9):0),hz+.4*wk,t<h+.5?-.6:1.35,t,t>h+.55?1:0,1.35);
  runners(t-a,'tr',[[-17,38,.3,4],[-14,44,.2,5],[16,42,-.2,5],[19,34,-.4,4.4]]);
  if(q>0){dust(60,0,G0+.5,26,17,q,{a:.75,sz:.30,up:.42,f:1.15,c:[1.08,.90,.66]});bits(FX.rk,90,0,G0+1,29,17,q,.42,RKC,{fl:G0+.1,stay:1,g:17,vy:1.1});FX.ring(0,0,G0+.6,26,6+40*q,1.2*Math.exp(-q*3),1,t);for(let i=0;i<14;i++){const an=i/14*TAU+.2,l=8+9*rnd(i);FX.pl.put(Math.cos(an)*(6.5+l*.4),G0+.12+.5*rnd(i+2),26+Math.sin(an)*(6.5+l*.4),1.9+1.2*rnd(i),.28,1.6+1.1*rnd(i+3),.35*Math.sin(an)+.1,an,-.4*Math.cos(an),RKC[i%3])}}
  else if(f>0)FX.pf.put(0,G0+.15,28,8*f,[.1,.08,.14],.5*f,3);
  finish(t,{mood:'gold',fill:1.3,kd:[-.7,.55,.55],ki:3.8,sz:60,sc:[0,G0,28]},{from:[lerp(5.2,6.8,UU(t,a,b)),G0+1.35,43.6],to:[lerp(1.2,3.2,UU(t,h+.4,b)),lerp(G0+9.5,G0+4.4,E3(UU(t,h-.3,h+.15))),26],fov:62,shake:1.1*pulse(t,h,.22),sat:1.2})},
 // nine rocks drop into the town, one after the other
 nine(t,a,b){begin('city',t);const u=UU(t,a,b),T0=Wd('nine',0,-.05),dT=(L.nine.e-T0-.25)/8;rocks(CT);RKS.forEach((r,i)=>{const h=T0+dT*i,f=EI(UU(t,h-.35,h),1.8),q=t-h,y1=r.position.y;if(t<h-.35){r.visible=false;return}r.position.y=lerp(y1+90,y1,f)+(q>0?.6*Math.exp(-q*8)*Math.sin(q*45):0);r.rotation.x+=(1-f)*3;if(q>0){const[x,z]=RKP[i];dust(20,x,y1-3,z,17,q,{a:.7,sz:.36,up:.5,f:1.7,s:i*30,c:[1.08,.92,.70]});FX.ring(i%5,x,y1-2,z,5+45*q,1.1*Math.exp(-q*4),1,t)}});
  // washing between two of them
  for(let i=0;i<9;i++){const k=(i+.5)/9,x=lerp(-13,14,k),z=lerp(35,22,k),y=G0+9.5-2.2*4*k*(1-k);FX.pl.put(x,y-1.0,z,.10,1.9,1.5,0,PI/2-.45+.1*Math.sin(t*3+i),.18*Math.sin(t*2.4+i),['#ff8aa0','#fff6e4','#4fb8c0','#ffd070','#fff6e4','#b080e0'][i%6]);FX.pl.put(lerp(-13,14,i/9),0,0,.01,.01,.01)}
  const fl=[...Array(9)].map((_,i)=>[(i%3-1)*34+6*rnd(i),0,-44-30*Math.floor(i/3),PI+.4*(rnd(i)-.5),0,.05*Math.sin(t+i),1,i<6]);fleet(CT,fl);gulls(t,-20,52,40,50,12,1.4);
  const an=lerp(-.75,-.30,E3(u));finish(t,{mood:'gold',fill:.9,sz:100,sc:[0,G0,40]},{from:[Math.sin(an)*66,lerp(50,44,u),34-Math.cos(an)*74],to:[lerp(4,0,u),4,lerp(48,44,u)],fov:58,shake:.35*(RKS.reduce((s,_,i)=>s+pulse(t,T0+dT*i,.09),0)),roll:.03})},
 // Zeno walks along the top of the wall and tells us
 wall(t,a,b){begin('city',t);const u=UU(t,a,b),x=-12+2.6*(t-a);rocks(CT);const z=put('zeno',x,WTOP+.02,.3,.55,{walk:(t-a)*8.5,stride:.55,face:'smirk',talk:say('rule',t),head:[-.02,.35,.04],aL:[.2,.1,0,.4],aR:[KF(t,[[a,.4],[a+.3,1.9]]),.12,0,1.0]},t);
  fleet(CT,[...Array(10)].map((_,i)=>[-50+i*17+6*rnd(i),0,-44-22*(i%3),PI/2+.3*(rnd(i)-.5),0,.05*Math.sin(t*1.1+i),1,1]));gulls(t,10,30,-50,30,8,1);blossom(t,x,WTOP,1,6,46,.12,1.6);
  finish(t,{mood:'gold',fill:1.7,kd:[-.55,.45,.35],ki:3.8,sz:44,sc:[x,WTOP,0],posts:[[0,-170,1,0]]},{from:[x+1.9,WTOP+1.9,5.4],to:[x-.1,WTOP+1.75,-.5],fov:54,ap:.25,focusAt:[x,WTOP+1.7,.4]})},
 // on the hill: someone is gone, and a light comes out
 grave(t,a,b){begin('hill',t);const u=UU(t,a,b),Y=hlH(1.1,.9);put('widow',1.15,Y-.05,.75,PI-.42,{face:'cry',lL:[1.5,1.6],lR:[.1,1.5],y:-.42,lean:.35,head:[.45,0,0],aL:[.9,.0,0,1.0],aR:[.9,.0,0,1.0]},t);stones([[-.35,-1.0,.16,0,1.25],[-4.4,-3.4,.2,.05],[4.8,-3.8,-.2,-.04],[-1.7,-6.2,.1,.03],[3.0,-7.5,-.1,.02]]);const st=[-.35,-1.0],y0=hlH(-.35,-1);for(let i=0;i<30;i++)PET.put(st[0]+(rnd(i)-.5)*2.4,y0+.16+.12*rnd(i+3),st[1]+.5+.9*rnd(i+5),.26,rnd(i)*6,rnd(i+1)*6,rnd(i+2)*6);
  const S0=[st[0],y0+1.1,st[1]+.3];const k=E1(UU(t,a+.15,b));GLW.put(S0[0],S0[1]+1.4*k,S0[2],1.0+.5*k,GOLDC,.9*k);flow(t,S0,[1.0,Y+1.4,.6],k*.8,{n:80,w:1.5,up:2.2,sz:.17});motes(t,0,Y,-2,8,70,.5,.08);blossom(t,0,0,-2,7,40,.12,1.2);gulls(t,2,12,-30,14,4,.8);
  finish(t,{mood:'gold',fill:1.0,sz:26,sc:[0,0,-2],amp:.8,pts:[[S0[0],S0[1]+1.5,S0[2]+.6,'#ffb04a',14*k,9,0]]},{from:[lerp(-3.6,-2.9,u),Y+1.55,lerp(7.6,6.9,u)],to:[lerp(.2,.45,u),Y+1.9,-1],fov:52,ap:.12,focusAt:[1,Y+1.2,.8]})},
 // the light goes in, and the stone bench breaks under her hand
 power(t,a,b){begin('hill',t);const h=Wd('rule',16,.02),q=t-h,u=UU(t,a,b),X=.6,Z=.6,Y=hlH(X,Z),cx=X+1.45,cz=Z+.75;const w=put('widow',X,Y,Z,.35,{face:q>0?'stun':'awe',look:q>0?[.7,-.5]:[0,0],lean:.02,head:[q>0?.12:-.05,q>0?.45:0,0],aL:[.3,.25,0,.5],aR:[1.1,.35,0,.4]},t);grab(w,'aR',[cx-.36,Y+2.0,cz-.05]);const o=q>0?E1(q*3):0;
  FX.pl.put(cx-.12*o,Y+.95,cz,.78,1.9,.78,0,.4,.05*o,'#fff2d8');FX.pl.put(cx+.35*o,Y+2.5-.15*o,cz,.78,1.3,.78,.1*o,.4+.3*o,-.42*o,'#fff2d8');FX.pl.put(cx,Y+.12,cz,1.3,.34,1.3,0,.4,0,'#f0dcb4');FX.pl.put(cx+.80*o,Y+3.2-.35*o,cz,1.25,.34,1.25,.1*o,.4+.3*o,-.42*o,'#f0dcb4');if(q>0){for(let i=0;i<9;i++)FX.pl.put(cx-.30+.09*(i%2)+.03*i,Y+1.95+(i-4)*.17,cz+.41,.04,.24,.04,0,.4,(i%2?.7:-.7),'#5a4030');bits(FX.rk,30,cx+.1,Y+1.95,cz+.4,2.6,q,.06,RKC,{fl:Y+.05,stay:1,g:8});dust(16,cx,Y+1.9,cz,1.5,q,{a:.6,sz:.4})}
  stones([[-2.6,-2.4,.16,0,1.25],[-5.4,-4.4,.2,.05],[4.8,-5.8,-.2,-.04],[-.7,-7.2,.1,.03]]);const k=UU(t,a-.5,h-.1);flow(t,[-2.4,Y+3.0,-2.2],[X,Y+1.7,Z+.1],.25+k*.8,{n:90,w:1.4,sz:.16});const gl=1-UU(t,h+.3,b)*.6;GLW.put(X,Y+1.7,Z+.4,1.7,GOLDC,.5*gl*k);motes(t,0,Y,-2,8,70,.5,.08);blossom(t,0,0,-2,7,40,.12,1.2);
  finish(t,{mood:'gold',fill:1.3,sz:26,sc:[0,0,-2],amp:.8,pts:[[X,Y+1.9,Z+1.6,'#ffb04a',11*gl*k,8,0]]},{from:[lerp(-1.0,-.6,u),Y+1.95,Z+lerp(6.4,5.8,u)],to:[X+.45,Y+2.05,Z],fov:46,shake:.10*pulse(t,h,.15),ap:.12,focusAt:[X,Y+2,Z]})},
 // somebody very small is holding his finger
 hold(t,a,b){begin('city',t);const h=Wd('gran',8,-.1),X=5,lf=E1(UU(t,h,h+.35),3),c=E3(UU(t,h-.3,h+.2));const sh=.07*Math.sin(t*31)*(1-lf*.5),P=[X-.92+sh,WTOP+1.62+.4*sh,.62];const T=OVER(t,{x:-9,y:-5,z:-30,lean:.42,turn:.30,head:[-.06,.22,-.05],look:[X,WTOP+2,0],ang:.6,lid:.2,noblink:1,jaw:.12,R:{at:[X-14,WTOP+7,-6],dir:[.86,-.34,.38],palm:[-.2,-.95,.1],curl:[.03,.74,.86,.92],th:.8,sp:.2,pole:[-1,.6,.1]}});tipTo(t,T,0,[P[0]-1.35,P[1]+.32,P[2]-.25]);
  put('gran',X,WTOP+.02,.6,.12,{face:lf>.5?'wise':'plain',lean:-.02,side:.05,aL:[.2,1.45,0,.12],aR:[.45,.22,0,.35],head:[-.03,.02,0],lL:[.15,.1],lR:[-.2,.15]},t,{lift:.60*lf,s:.80});grab(CH.gran,'aL',P);
  dust(5,X,WTOP,.6,1.6,.2+.3*Math.abs(Math.sin(t*3)),{a:.18,sz:.3});blossom(t,X,WTOP,1,6,36,.12,1.5);WND.value=1.6;gulls(t,-20,40,-40,20,6,1.2);
  finish(t,{mood:'gold',fill:1.9,kd:[.5,.5,.5],ki:3.9,sz:40,sc:[X,WTOP,0]},{from:M3([X+3.4,WTOP+1.5,15.5],[X+.35,WTOP+1.75,5.0],c),to:M3([X-5.6,WTOP+7.2,-8],[X-.12,WTOP+1.95,.5],c),fov:lerp(62,44,c),shake:.05})},
 // one push
 push(t,a,b){begin('city',t);const h=a+.50,q=t-h,X=-4,k=E1(UU(t,h,h+.75),3);const P=[X+.2,WTOP+3.05,-.2];G(t,OVER(t,{x:5,y:lerp(-6,-10,k),z:lerp(-34,-60,k),lean:lerp(.42,-.12,k),head:[lerp(-.10,-.25,k),-.16,0],look:[X,WTOP+2,0],ang:lerp(.4,-.7,k),lid:lerp(.15,-.05,k),noblink:1,jaw:.5*k,R:{at:M3([P[0]-4.3,P[1]+7.4,-9.5],[P[0]-13,P[1]+38,-50],k),dir:M3([.42,-.60,1],[-.2,.8,.9],k),palm:[0,-1,.1],curl:.35-.25*k,th:.3,sp:.5+k,pole:[-1,.5,-.2]}}));
  put('gran',X,WTOP+.02,.6,PI-.45,{face:'plain',lean:q>0?.18*Math.exp(-q*2):-.1,aL:[q>0?1.75:2.6,.0,0,q>0?.02:.9],aR:[.5,.25,0,.35],lL:[.45,.3],lR:[-.35,.1]},t,{lift:.0,s:.80});if(q>0){FX.ring(0,P[0],P[1]-.6,-3-60*q,3+34*q,.55*Math.exp(-q*2.6),0,t);dust(30,X,WTOP+.1,-2,9,q,{a:.5,sz:.34,zz:1.6,c:[1.06,.96,.84]});for(let i=0;i<30;i++){const p=q*1.4;FX.pf.put(X+(rnd(i)-.5)*14*p,WTOP+2+(rnd(i+2)-.4)*13*p,-3-52*p*(.5+rnd(i+4)),2+6*p,[1.04,1,.94],.4*Math.exp(-q*2),i)}}
  finish(t,{mood:'gold',fill:1.6,kd:[-.5,.5,.45],ki:3.9,sz:50,sc:[X,WTOP,-10]},{from:[X+3.6,WTOP+2.3,7.8],to:[X+.6,WTOP+lerp(4,9,k),-12],fov:62,shake:.5*pulse(t,h,.16)})},
 // so many funerals
 fun(t,a,b){begin('hill',t);const u=UU(t,a,b),X=0,Z=1.5,Y=hlH(X,Z),L=[];for(let r=0;r<13;r++)for(let c=0;c<17;c++){const x=(c-8)*2.3+(r%2)*1.1,z=-1.4-r*1.75;if(Math.abs(x)<1.0&&r<1)continue;L.push([x,z,.15*(rnd(r*17+c)-.5),.07*(rnd(r*17+c+5)-.5),.80+.35*rnd(r*17+c+9)])}stones(L);L.forEach(([x,z],i)=>{const y=hlH(x,z);GLW.put(x+.35,y+.22,z+.5,.26,[2.2,1.0,.3],.55+.2*Math.sin(t*9+i));if(i%2===0)flow(t+i,[x,y+1.5,z],[X,Y+1.4,Z],((t*.55+rnd(i))%1),{n:5,w:.8,up:2.0,sz:.15,k:.9})});
  put('gran',X,Y,Z,.0,{face:'plain',aL:[.75,.0,0,1.25],aR:[.35,.2,0,.4],head:[.02,.06*Math.sin(t*1.6),.0]},t,{helm:1,s:.80});for(let i=0;i<24;i++)PET.put(X-.28+(rnd(i)-.5)*.62,Y+1.42+(rnd(i+2)-.5)*.42,Z+.62+(rnd(i+3)-.5)*.35,.20,rnd(i)*6,rnd(i+1)*6,0);GLW.put(X,Y+1.4,Z+.4,1.9,GOLDC,.3+.1*Math.sin(t*5));motes(t,0,Y,-4,10,60,.5,.09);blossom(t,0,0,-2,8,40,.12,1.2);
  finish(t,{mood:'gold',fill:1.4,sz:34,sc:[0,0,-6],pts:[[X,Y+1.8,Z+2,'#ffb04a',9,8,0]],amp:.8},{from:[-.5,Y+lerp(1.8,3.4,E3(u)),Z+lerp(3.4,7.4,E3(u))],to:[lerp(0,-.8,u),Y+lerp(1.75,2.0,u),Z-3],fov:54})},
 // the goldfish
 fish(t,a,b){begin('city',t);const u=UU(t,a,b),X=-18.4,Z=44,Y=G0,h=Wd('fish',10,.02),q=t-h;const TB=Y+1.05;
  // his table, the bowl, the jar
  FX.pl.put(X+1.5,Y+.98,Z+.9,3.6,.14,1.5,0,0,0,'#a9703c');[-1,1].forEach(s=>FX.pl.put(X+1.5+s*1.6,Y+.5,Z+.9,.16,1,1.2,0,0,0,'#7a4a28'));const un=put('uncle',X+1.5,Y,Z-.25,0,{face:q>0?'stun':'cry',look:q>0?[0,-.6]:[0,-.4],lean:.12,head:[.20,0,.03*Math.sin(t*9)],aL:[1.1,-.1,0,.8],aR:[1.1,-.1,0,.8]},t);
  const j=prop('jar',X+1.5,TB,Z+.75,.4,.95),pop=q>0;j.lid.position.set(0,.98+(pop?q*13:0),pop?q*2:0);j.lid.rotation.set(pop?q*14:0,0,pop?q*9:0);j.lid.visible=!(q>.5);if(!pop)j.rotation.z=.03*Math.sin(t*40)*UU(t,h-.7,h);grab(un,'aL',[X+1.13,TB+.45,Z+.72]);grab(un,'aR',[X+1.6,TB+(pop?1.35:1.02),Z+.80]);
  const bx=X+.05,bz=Z+.85;GLW.put(bx,TB+.55,bz,.55,[.5,1.2,1.3],.3);prop('bowl',bx,TB,bz,0,1);const f=prop('fish',bx,TB+.62+.02*Math.sin(t*2),bz,.5,.95,0,PI);const k=E1(UU(t,a+.2,h-.4));flow(t,[bx,TB+.8,bz],[X+1.5,Y+1.7,Z+.1],k,{n:26,w:.35,up:.7,sz:.07});
  if(pop){FX.star(X+1.5,TB+1.0,Z+.9,2.6*E1(q*5),1.3*Math.exp(-q*4),t);bits(FX.sp,0,0,0,0,0,0,0,[0]);dust(12,X+1.5,TB+1.1,Z+.8,1.6,q,{a:.6,sz:.4,up:1});for(let i=0;i<16;i++)FX.rk.put(X+1.5+(rnd(i)-.5)*3*q,TB+1+q*(4+3*rnd(i+1))-7*q*q,Z+.9+(rnd(i+2)-.3)*2*q,.09,.12,.09,q*9,i,0,['#5a7a2a','#7a9a3a'][i%2])}
  mob('ts',[[X-2.6,,Z-3.2,.5],[X+4.9,,Z-3.4,-.4]]);
  finish(t,{mood:'gold',fill:1.4,kd:[.55,.6,.55],ki:3.6,sz:26,sc:[X,Y,Z]},{from:[X+lerp(1.1,1.0,u),Y+2.45,Z+lerp(5.4,4.8,u)],to:[X+1.0,Y+1.75,Z],fov:52,shake:.12*pulse(t,h,.18),ap:.2,focusAt:[X+1.4,Y+1.7,Z+.4]})},
 sob(t,a,b){begin('city',t);const X=-18.4,Z=44,Y=G0,u=UU(t,a,b);put('uncle',X+1.5,Y,Z-.25,0,{face:'sob',talk:0,lean:-.08+.05*Math.sin(t*22),head:[-.28+.06*Math.sin(t*22),0,.06],aL:[1.6,-.35,0,1.6],aR:[1.6,-.35,0,1.6]},t);const f=prop('fish',X+1.5,Y+1.70,Z+.62,.5,1.25,0,PI);grab(CH.uncle,'aL',[X+1.12,Y+1.62,Z+.58]);grab(CH.uncle,'aR',[X+1.88,Y+1.62,Z+.58]);for(let i=0;i<14;i++){const p=(t*1.7+i/14)%1,s=i%2?1:-1;FX.pf.put(X+1.5+s*(.25+.9*p),Y+2.45+.9*p-2.6*p*p,Z+.45+.5*p,.07,[.75,1.1,1.5],.9*(1-p),i)}mob('ts',[[X-1.2,,Z-3.2,.5],[X+4.3,,Z-3.4,-.4]]);
  finish(t,{mood:'gold',fill:1.6,kd:[.55,.6,.55],ki:3.4,sz:26,sc:[X,Y,Z]},{from:[X+1.5,Y+2.0,Z+lerp(3.5,2.9,u)],to:[X+1.5,Y+2.25,Z],fov:48,roll:.05})},
 // the weakest kid in town
 me(t,a,b){begin('city',t);const u=UU(t,a,b),h=Wd('zeno',5,-.1),k=UU(t,h,h+.2),X=9,Z=40;
  const z=put('zeno',X,G0,Z,-.10,k<.5?{face:'smirk',talk:say('zeno',t),aL:[.2,.1,0,.4],aR:[1.5,.9,-1.3,2.1],head:[-.05,0,.08]}:{face:'effort',talk:0,crouch:.55,lean:.45,head:[-.35,.04*Math.sin(t*34),0],aL:[1.0,.1,0,.2],aR:[1.0,.1,0,.2]},t);
  const j=prop('jar',X-.06,G0+(k>.5?.03*Math.abs(Math.sin(t*20)):0),Z+.78,.4,.82,0,k>.5?.05*Math.sin(t*26):0);j.lid.visible=true;j.lid.position.set(0,.98,0);j.lid.rotation.set(0,0,0);if(k>=.5){grab(z,'aL',[X-.38,G0+.42,Z+.72]);grab(z,'aR',[X+.28,G0+.42,Z+.72]);for(let i=0;i<4;i++){const p=(t*1.8+i/4)%1;FX.pf.put(X+(i%2?1:-1)*(.35+.4*p),G0+1.95+.5*p-1.1*p*p,Z+.3,.06,[.8,1.15,1.6],.9*(1-p),i)}}
  // the other children: a boulder each, one hand
  [[-1.75,-2.0,.35],[1.7,-2.3,-.35],[-.3,-5.4,.1],[3.4,-5.2,-.4]].forEach(([dx,dz,ry],i)=>{const x=X+dx+.12*Math.sin(t*5+i),y=G0+.07*Math.abs(Math.sin(t*5+i));CW.tc[[1,0,4,3][i]].set(CT,[[x,y,Z+dz,ry,.68]]);const c=Math.cos(ry),sx=.42;FX.rk.put(x+sx*c,y+2.72,Z+dz-sx*Math.sin(ry)+.15,.82,.74,.80,.2,i+.3*Math.sin(t*2),.1,['#c9b48c','#b9a27c','#d8c49c','#a99a8a'][i])});
  blossom(t,X,G0,Z,6,24,.12,1.2);finish(t,{mood:'gold',fill:1.6,kd:[.5,.55,.6],ki:3.6,sz:26,sc:[X,G0,Z]},{from:[X+lerp(.35,.2,u),G0+1.6,Z+lerp(5.9,5.2,u)],to:[X-.02,G0+1.75,Z-1],fov:54,ap:.14,focusAt:[X,G0+1.3,Z+.2]})},
 // ...loses to a baby
 arm(t,a,b){begin('city',t);const h=Wd('zeno',15,.03),q=t-h,X=9,Z=40,TY=G0+.86,f=E1(q*4.2,2),u=UU(t,a,b);FX.pl.put(X-.03,TY-.08,Z,.80,.15,1.2,0,0,0,'#a9703c');[-1,1].forEach(s=>FX.pl.put(X-.03+s*.28,G0+.38,Z,.14,.80,.9,0,0,0,'#7a4a28'));FX.pl.put(X+.72,G0+.26,Z,.66,.52,.8,0,.2,0,'#e0603a');
  const wb=.04*Math.sin(t*40)*(q<0),C0=[X+.02+wb,TY+.44,Z+.16],C1=[X-.34,TY+.06,Z+.50],P=q>0?M3(C0,C1,f):C0;const fl=UU(q,.03,.42);const z=put('zeno',X-.60+(q>0?-.38*fl:0),G0+(q>0?1.5*Math.sin(fl*PI)*.8+.15*fl:0),Z+(q>0?1.0*fl:0),PI/2-.45,{face:q>0?'shock':'effort',lean:.16,head:[q>0?0:-.15,.5,0],aL:[.6,.2,0,1.2],aR:[1.2,.1,0,.6],lL:q>0?[-.6,.8]:[.2,.1],lR:q>0?[.7,1.2]:[-.25,.15]},t,{rx:q>0?-5.6*fl:0,rz:0});if(q<.05)grab(z,'aR',[P[0]-.06,P[1],P[2]]);
  const bb=put('baby',X+.60,G0+.42,Z-.05,-PI/2+.62,{face:q>0?'joy':'plain',aL:[.5,.3,0,.6],aR:[1.4,.1,0,.4],head:[-.08,.25,q>0?.12*Math.sin(t*14):0],lL:[1.5,1.3],lR:[1.5,1.3],y:-.25+(q>0?.14*Math.abs(Math.sin(t*12)):0)},t,{s:.62});if(q<.35)grab(bb,'aR',[P[0]+.07,P[1]+.02,P[2]]);else grab(bb,'aR',[X+.62,TY+1.15,Z+.35]);
  if(q>0){FX.star(P[0],TY+.1,P[2]+.1,1.7*E1(q*5),.9*Math.exp(-q*5),t);dust(14,P[0],TY,P[2],1.5,q,{a:.6,sz:.4});for(let i=0;i<8;i++)FX.rk.put(P[0]+(rnd(i)-.5)*3*q,TY+3*q*rnd(i+2)-6*q*q,P[2]+(rnd(i+3)-.5)*3*q,.09,.05,.07,q*9,i,0,'#a9703c')}
  [[-2.7,-2.5,.5],[-.9,-3.0,.2],[1.0,-3.0,-.1],[2.5,-2.4,-.5]].forEach(([dx,dz,ry],i)=>(q>0?CW.tc:CW.ts)[[0,1,3,4][i]].set(CT,[[X+dx,G0+(q>0?.18*Math.abs(Math.sin(t*11+i)):0),Z+dz,ry,  .70]]));
  finish(t,{mood:'gold',fill:1.6,kd:[.5,.55,.6],ki:3.6,sz:26,sc:[X,G0,Z]},{from:[X+.25,G0+1.75,Z+lerp(4.9,4.4,u)],to:[X+.05,G0+1.45,Z],fov:52,shake:.30*pulse(t,h,.16),roll:-.03,ap:.12,focusAt:[X,G0+1.5,Z]})},
 // on the wall with grandma
 lucky(t,a,b){begin('city',t);const u=UU(t,a,b),X=-58,Y=WTOP+.02,Z=.4,pat=Math.sin((t-a)*9)*(1-UU(t,b-.5,b));FX.pl.put(X,Y+.38,Z-.2,3.2,.20,1.0,0,0,0,'#b87c46');[-1,1].forEach(s=>FX.pl.put(X+s*1.2,Y+.15,Z-.2,.3,.4,.8,0,0,0,'#7a4a28'));
  const sw=.12*Math.sin(t*3);const z=put('zeno',X+.62,Y-.17,Z,-.22,{face:'pout',head:[.10+.05*pat,-.35,-.06+.05*pat],lL:[1.5,1.3+sw],lR:[1.5,1.3-sw],aL:[.5,.1,0,.5],aR:[.5,.1,0,.5],look:[-.5,-.3]},t);const g=put('gran',X-.62,Y-.17,Z,.25,{face:'gentle',talk:say('lucky',t),head:[.05,.45,.10],lL:[1.5,1.35],lR:[1.5,1.35],aL:[.6,.1,0,.6],aR:[.6,.1,0,.6],look:[.5,-.2]},t,{helm:0,stick:0,s:.74});const H=wp(z.u,-.42,.98+.10*Math.max(0,pat),.16);grab(g,'aR',[H.x,H.y,H.z],[.2,-.8,-.3]);
  fleet(CT,[...Array(7)].map((_,i)=>[X-34+i*13,0,-40-24*(i%3),PI/2+.3*(rnd(i)-.5),0,.05*Math.sin(t*1.1+i),1,1]));gulls(t,X,30,-40,26,8,1);blossom(t,X,WTOP,0,6,30,.12,1.2);
  finish(t,{mood:'gold',fill:1.9,kd:[-.5,.45,.55],ki:3.3,sz:36,sc:[X,WTOP,0]},{from:[X+lerp(.5,.25,u),Y+1.55,Z+lerp(5.0,4.3,u)],to:[X,Y+1.45,Z-1],fov:50,ap:.16,focusAt:[X,Y+1.4,Z+.2]})},
});
// ---------- the order of the shots ----------
function cuts(){const C=[],N=[],add=(n,s,o)=>{C.push([s,null,o]);N.push(n)};
 add('eye',0);add('boy',Wd('hook',8,-.12));add('slam',Wd('hook',11,-.12));add('nine',S0('nine',-.18));add('wall',S0('rule',-.12));add('grave',Wd('rule',6,-.08));add('power',Wd('rule',13,-.10));add('hold',S0('gran',-.12));add('push',Wd('gran',10,-.12));add('fun',Wd('gran',13,-.22));add('fish',S0('fish',-.10));add('sob',S0('unc',-.06));add('me',S0('zeno',-.18));add('arm',Wd('zeno',8,-.10));add('lucky',S0('lucky',-.14));
 window.NAMES=N;C.forEach((c,i)=>{const f=A[N[i]],s=c[0],e=i<C.length-1?C[i+1][0]:END;c[1]=t=>f(t,s,e)});return C}
const S0=(id,d=0)=>L[id].s+d;

// lighter to draw, same picture
slim(CT,34);[HIL,BCH,RMX,SEA].forEach(s=>slim(s,0));slim(TI);RKS.forEach(r=>slim(r));Object.values(CH).forEach(r=>slim(r));Object.values(PR).forEach(r=>r&&r.isObject3D&&slim(r));Object.values(CW).forEach(k=>k.forEach(c=>c.m.forEach(q=>slim(q))));[FLT.a,FLT.b,FLT.s].forEach(q=>slim(q));
