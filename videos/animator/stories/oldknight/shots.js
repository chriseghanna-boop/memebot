// The film: every shot is a function of time (t), its own start (a) and end (b). This is the test hit: shots 8 to 12 of the script.
const UU=(t,a,b)=>clamp((t-a)/(b-a)),E1=k=>1-Math.pow(1-k,2.4),v3=v3l;
const SUN=[-.05,.27,-1],SKY0=makeSky({top:'#1a2a58',mid:'#5a4a78',hor:'#e08a5a',gnd:'#2a2430',sunC:'#ff9a50',cl:'#c87a6a',cd:'#2c2a4c',cov:.60,sun:SUN,star:0,disc:1.2,seed:5.1,k:.95}),SKY1=makeSky({top:'#2f55a0',mid:'#e08a4a',hor:'#ffc66a',gnd:'#3a2a24',sunC:'#ffbe62',cl:'#ffc08a',cd:'#a0607a',cov:.30,sun:SUN,star:0,disc:1.6,seed:2.3,k:1.05});
const GS=22,BX=-.5,BZ=.55,BRY=2.6,GY=-13;
const v=(x,y,z)=>new THREE.Vector3(x,y,z),NO=new THREE.Object3D();
// one frame. o: blk (0-1, how much the giant hides the sun), wind, sky, fire, b (Bram's pose), g (giant: x,y,z,rx + pose), fish ('on','off',[x,y,z,rx,ry,rz])
function world(t,o,c){const s=WA,f=1+.09*Math.sin(t*11.3)+.07*Math.sin(t*19.7+1),K=o.blk??1,w=o.wind??1,sk=o.sky?SKY1:SKY0,d=sk.dir,fire=o.fire??1,[x,y,z]=s.fp;
 s.gt.value=t;s.gw.value=clamp((w-1)/11);s.fm.uniforms.t.value=t;s.fm.uniforms.ln.value=.08*Math.sin(t*2)+clamp((w-1)/11)*1.1;s.fm.uniforms.hk.value=fire*(1-.45*clamp((w-1)/11));
 s.fl.intensity=(o.fli??lerp(9,20,K))*f*fire;s.fl.position.set(x+.05*Math.sin(t*9),y+.6+.05*Math.sin(t*13),z+.05*Math.cos(t*7.7));s.ember.material.color.setRGB(3.2*f,.75*f,.1);
 s.key.color.set(mix('#ffb060','#7f8fc0',K));s.key.intensity=lerp(o.key??3.6,.55,K);s.key.target.position.set(0,0,0);s.key.position.set(d.x*50,Math.max(d.y,.27)*50,d.z*50);
 RIM.value.set(mix('#ffd090','#ffb878',K));RIMK.value=o.rimK??lerp(.7,.45,K);
 // Bram on his log
 const B=o.b||{},r=BR;r.visible=!o.nob;s.lg.visible=s.helm.visible=!o.nob;const gy=landH(BX,BZ);s.lg.position.set(BX,gy-.02,BZ);s.lg.rotation.y=BRY+.12;s.helm.position.set(BX-1.05,landH(BX-1.05,BZ-.55)+.0,BZ-.6);s.helm.rotation.set(-.25,BRY-.5,.2);
 r.position.set(BX,gy-.20,BZ);r.rotation.set(0,BRY,0);r.scale.setScalar(.72);pz(r,{sit:1.42,aL:[1.42+.02*Math.sin(t*1.3),-.05],aR:[.75,-.25],face:'nap',lean:.06,head:[.18,0,.05],br:.014,...B},t);r.lL.rotation.z=-.07;r.lR.rotation.z=.07;blow(r,t,w);
 const F=o.fish||'on';r.fish.visible=F==='on';r.free.visible=Array.isArray(F);if(r.free.visible){r.free.position.set(F[0],F[1],F[2]);r.free.rotation.set(F[3]||0,F[4]||0,F[5]||0);r.free.scale.setScalar(.72)}
 // the giant
 const G=o.g,q=GI;q.visible=!!G;if(G){q.position.set(G.x??-3,G.y??GY,G.z??-70);q.rotation.set(G.rx||0,G.ry||0,G.rz||0,'YXZ');q.scale.setScalar(GS);pz(q,{aL:[.12,.22],aR:[.12,.22],br:.012,noblink:1,face:'neutral',...G.p},t);if(G.legs){q.lL.rotation.set(-G.legs,0,-.16);q.lR.rotation.set(-G.legs*.93,0,.2)}const e=G.eye??1;q.eye.color.setRGB(9*e+.02,5.6*e+.02,1.6*e+.02);q.mo.scale.y=1+(G.mouth||0)*2.2;q.mo.position.y=.17-.06*(G.mouth||0)}
 s.gl.intensity=(o.gl??(G?260:0))*(.9+.1*f);s.gl.color.set(o.glc||'#ff9a58');s.gl.position.set(...(o.glp||[14,6,-38]));
 const u=s.w.material.uniforms;u.t.value=t*.8;u.sky.value=sk.tex;u.skyK.value=lerp(1,.5,K);u.sunD.value.copy(d);u.sunC.value.copy(C3('#ffb45a',1.6*(1-K)+.05));u.deep.value.set('#0b2436');u.shal.value.set('#2a5a5c');u.foam.value.copy(C3('#ffdcb4',lerp(.9,.3,K)));u.amp.value=o.amp??.55;if(G&&!G.legs)u.posts.value[0].set(G.x??-3,G.z??-70,10,1.6);else u.posts.value[0].set(0,0,0,0);
 // sparks from the fire
 const wk=clamp((w-1)/11);for(let i=0;i<60;i++){const l=1.4+1.4*rnd(i+3),p=((t+rnd(i)*9)%l)/l,a=rnd(i+5)*TAU+t*.6;NO.position.set(x+Math.cos(a)*(.1+.4*p*rnd(i+7))+wk*(rnd(i+2)-.5)*2*p,y+.3+p*(1.6+2.0*rnd(i+8))*(1-.6*wk),z+Math.sin(a)*(.1+.4*p)+.5*p*p+wk*p*7);NO.rotation.set(0,0,0);NO.scale.setScalar((1-p)*(.6+.9*rnd(i+4))*fire*(1+wk));NO.updateMatrix();s.sp.setMatrixAt(i,NO.matrix)}s.sp.instanceMatrix.needsUpdate=true;
 // effects
 const P=s.PF;P.reset();for(let i=0;i<7;i++){const p=((t*.2+i/7)%1);P.put(x+.2*Math.sin(p*5+i)+p*.5,y+1.0+p*3.6,z+p*.5+wk*p*5,.35+p*1.5,v3([.32,.32,.38],[1.0,.72,.5],1-K),.16*Math.sin(p*PI)*fire)}
 s.rings.forEach(r=>r.visible=false);s.stk.visible=s.boom.visible=false;s.rk.visible=!!o.rocks;s.face.intensity=0;if(o.fx)o.fx(s,P,K);P.end();
 if(c.fill){s.face.intensity=c.fill;s.face.color.set(c.fillC||'#ffb070');s.face.position.set(...c.fillP)}
 shoot(s,t,{sky:sk,skyK:lerp(1,.62,K),mirror:o.nomir?undefined:s.w,water:s.w,env:lerp(1.0,.60,K),fog:lerp(.0022,.0034,K),fogH:.012,fog0:14,fogC:mix('#e89a5c','#4a4a74',K),fogS:mix('#ffcf86','#d8805a',K),exp:lerp(1.02,1.12,K),sat:1.16,con:.38,bloom:.12,th:1.1,rays:lerp(.32,.14,K),raysC:'#ffb468',gain:'#fffaf2',vig:.38,aoR:.8,hand:.015,...c})}
const ring=(i,x,y,z,r,k,flat,t)=>{const q=WA.rings[i];q.visible=k>.004;q.position.set(x,y,z);q.scale.setScalar(r);if(flat)q.rotation.set(-PI/2,0,0);else q.rotation.set(0,0,0);q.material.uniforms.k.value=k;q.material.uniforms.t.value=t};
const flashInv=()=>{g.save();g.filter='grayscale(1) contrast(4.5) invert(1)';g.drawImage(g.canvas,0,0);g.restore()};
const white=k=>{if(k<=0)return;g.save();g.globalAlpha=clamp(k);g.fillStyle='#fff3dc';g.fillRect(0,0,W,H);g.restore()};
const bar=k=>{if(k<=0)return;g.save();g.fillStyle='#000';g.fillRect(0,0,W,150*k);g.fillRect(0,H-150*k,W,150*k);g.restore()};
const HD=[-.42,1.62,.40];// Bram's face, roughly
const FT0=(()=>{const r=BR;r.position.set(BX,landH(BX,BZ)-.20,BZ);r.rotation.set(0,BRY,0);r.scale.setScalar(.72);pz(r,{sit:1.42,aL:[1.42,-.05],lean:.06},0);r.updateWorldMatrix(true,true);const p=r.fish.getWorldPosition(v(0,0,0));return[p.x,p.y,p.z]})();window.FT0=FT0;// where the fish sits over the fire
const A={
 // the sun goes out: the giant gets up out of the lake in front of it
 rise(t,a,b){const k=UU(t,a,b),u=E1(UU(t,a-.5,b-.5));world(t,{blk:ease(t,a-.35,a+1.0),g:{z:-66,y:GY-30*(1-u),p:{lean:.05+.10*u,head:[.18,.05,0]},eye:ease(t,a+.2,a+.7)},amp:1.1,fx:(s,P)=>{for(let i=0;i<70;i++){const an=rnd(i)*TAU,l=.9+.7*rnd(i+3),p=((t+rnd(i+1)*3)%l)/l;P.put(-3+Math.cos(an)*(13+9*p),(10+8*rnd(i+6))*4*p*(1-p)*.55,-66+Math.sin(an)*(11+8*p),4+6*p,[.62,.55,.62],.42*Math.sin(p*PI)*(1-.6*k))}}},{from:v3([.75,1.55,6.6],[.6,1.45,5.7],k),to:v3([-.3,7.4,-14],[-.35,8.2,-14],k),fov:67,shake:.10*(1-k)})},
 // the giant bends down
 giant(t,a,b){const k=UU(t,a,b),m=t>a+.25?.5+.5*Math.abs(Math.sin(t*9)):0;world(t,{nob:1,nomir:1,g:{z:-66,p:{lean:.42,head:[.12,.02,.05*Math.sin(t*3)],aL:[.5,.35],aR:[.5,.35]},mouth:m,eye:1.25},gl:520,glp:[10,12,-34]},{from:v3([5,8,-16],[3,10,-22],E1(k)),to:v3([-3,38,-54],[-3,39.5,-54],k),fov:58,shake:.35*m,fog:.0026})},
 // one eye opens
 eye(t,a,b){const o=t>a+.62;const k=UU(t,a,b),wd=[4.86,5.16,5.52,5.76].some(s=>t>s&&t<s+.2);world(t,{nomir:1,b:{face:o?'oneeye':'nap',head:[lerp(.2,-.02,ease(t,a+.4,a+.75)),.06,.03],talk:wd?.35+.5*Math.abs(Math.sin(t*17)):0,noblink:1},fli:16},{from:v3([.16,1.62,-1.95],[.02,1.60,-1.6],E1(k)),to:v3([-.36,1.46,.5],[-.40,1.50,.5],k),fov:43,ap:.3,focusAt:HD,fill:.8,fillP:[.2,1.1,-.9],rimK:.8})},
 // the fist comes down
 fist(t,a,b){const k=UU(t,a,b),q=Math.pow(k,2.2);world(t,{blk:1,wind:1+3*q,b:{face:'nap'},g:{z:-46,p:{lean:lerp(.05,.62,q),head:[-.1,0,0],aR:[lerp(3.0,1.62,q),lerp(.1,-.2,q)],aL:[.3,.4]},mouth:1,eye:1.4},gl:480,glp:[8,5,-22],amp:1},{from:v3([.9,1.12,4.0],[.75,1.05,3.5],k),to:v3([-.8,8.6,-14],[-.5,6.6,-14],k),fov:76,shake:.16+.5*q})},
 // slow motion: the smallest flick you ever saw
 flick(t,a,b){const h=a+.42,k=UU(t,a,b),q=ease(t,h-.22,h),af=Math.max(0,t-h),B0=1.42-.10*ease(t,a,h-.22)+.34*q;const w0=1+2.2*UU(t,h,b);
  world(t*.35+3,{wind:w0,fli:7,b:{aL:[B0,-.05],face:'oneeye',noblink:1},fish:af>0?[FT0[0]-.02+.06*af,FT0[1]+.16+.55*af,FT0[2]-.03-.8*af,.6*af,BRY-PI/2+1.2*af,.7+2.6*af]:'on',g:{z:-46,p:{lean:.62,head:[-.1,0,0],aR:[1.62-.05*k,-.2],aL:[.3,.4]},mouth:1,eye:1.4},gl:480,glp:[8,5,-22],fx:(s,P)=>{if(af>0){ring(0,FT0[0],FT0[1]+.16,FT0[2]-.05,.12+1.9*E1(UU(t,h,h+.55)),.8*(1-UU(t,h,h+.6)),0,t);ring(1,FT0[0],FT0[1]+.16,FT0[2]-.1,.05+1.0*E1(UU(t,h+.06,h+.6)),.6*(1-UU(t,h+.06,h+.62)),0,t)}}},
  {from:v3([1.75,.72,1.15],[1.55,.70,.85],k),to:v3([.30,1.10,-1.0],[.36,1.22,-1.0],k),fov:56,ap:.10,focusAt:FT0,fill:1.4,fillP:[1.4,1.2,.2]});bar(1);if(af>0&&af<.04)flashInv()},
 // the hit
 hit(t,a,b){const i0=a+.17,st=.20,tt=t-i0,q=Math.max(0,tt-st),on=tt>0,op=q>0,C=[-3,25,-62],fall=Math.min(1,q/2.0),fl=fall*fall*(1.25-.25*fall),land=Math.max(0,q-1.85);const w=op?1+11*Math.exp(-Math.pow((q-.55)/.5,2))+2.4*Math.exp(-q*.8):1.2;
  world(t,{blk:op?0:1,sky:op?1:0,key:3.8,wind:w,fish:on?'off':'off',b:{aL:[1.62,-.05],face:'nap',lean:.06},amp:op?1.1:.8,rocks:op,
   g:{z:-64-34*(1-Math.pow(1-Math.min(1,q/1.9),2)),y:GY+34*q*Math.max(0,1.5-q)*.8-(land>0?8*Math.min(1,land*2):0),rx:-1.52*fl,rz:.12*fl,p:on?{lean:-.25,head:[-.6,0,0],aL:[1.3+.5*Math.sin(q*9),.7],aR:[2.2+.5*Math.cos(q*9),.7]}:{lean:.5,aR:[1.7,-.1],aL:[.3,.4]},mouth:1,eye:op?.15:1.2},gl:op?1300:480,glp:op?[10,20,-36]:[8,5,-30],glc:'#ffb060',
   fx:(s,P,K)=>{const F=v(FT0[0],1.25,FT0[2]),e=v(...C),kS=UU(t,a,i0),dir=e.clone().sub(F),L2=dir.length();if(tt<st+.25){s.stk.visible=true;s.stk.position.copy(F);s.stk.quaternion.setFromUnitVectors(v(0,1,0),dir.clone().normalize());const wd=.05+.35*kS;s.stk.scale.set(wd,L2*Math.pow(kS,.6),wd);s.stk.material.uniforms.k.value=on?1-UU(tt,0,st+.25):1}
    if(on){s.boom.visible=tt<st+.6;s.boom.position.copy(e);s.boom.lookAt(CAM.position);s.boom.scale.setScalar((op?16:11)+26*E1(UU(tt,0,.4)));s.boom.material.uniforms.k.value=(op?1.5:.22)*(1-UU(tt,st,st+.6));s.boom.material.uniforms.t.value=t}
    if(op){ring(0,C[0],.35,-60,8+190*Math.pow(q,.8),1.1*Math.exp(-q*1.3),1,t);ring(1,C[0],C[1],C[2],6+150*Math.pow(q,.75),1.0*Math.exp(-q*2.2),0,t);ring(2,C[0],C[1],C[2]+4,3+75*Math.pow(q,.8),.9*Math.exp(-q*2.6),0,t);ring(3,C[0],.4,-60,4+90*Math.pow(q,.9),.8*Math.exp(-q*1.5),1,t);
     // the lake splits along the line of the shot
     const W2=[.80,.58,.40];for(let i=0;i<150;i++){const u=rnd(i+1),z=lerp(-7,-58,u),j=i%2?1:-1,dl=.10*(u)+.0,q2=Math.max(0,q-dl),vy=(9+10*rnd(i+2))*(.55+.7*u),yy=vy*q2-9.5*q2*q2;if(q2<=0||yy<-1.5)continue;P.put(lerp(.4,-3,u)+j*(.8+5.5*q2*(.5+.8*u)+rnd(i+4)),yy,z,(1.6+3.4*u)*(1+1.5*q2),W2,.75*Math.min(1,q2*12)*Math.exp(-q2*1.0))}
     // dust off the chest, and the splash when it lands
     for(let i=0;i<60;i++){const an=rnd(i+9)*TAU,sp=(16+44*rnd(i+8));P.put(C[0]+Math.cos(an)*sp*E1(Math.min(1,q)),C[1]+Math.sin(an)*sp*.8*E1(Math.min(1,q))-3*q*q,C[2]-6*rnd(i)-14*q,8+13*q,[.95,.72,.5],.42*Math.exp(-q*1.9))}
     if(land>0)for(let i=0;i<130;i++){const an=rnd(i+19)*TAU,sp=6+16*rnd(i+18),vy=22+40*rnd(i+17),yy=vy*land-26*land*land;if(yy<-3)continue;P.put(-3+Math.cos(an)*(14+sp*land*1.6),yy,-112+Math.sin(an)*(14+sp*land),9+14*land,W2,.85*Math.min(1,land*9)*Math.exp(-land*.8))}
     for(let i=0;i<90;i++){const an=rnd(i+29)*TAU,sp=10+34*rnd(i+28),vz=(i%4===0?26:6)*rnd(i+27);NO.position.set(C[0]+Math.cos(an)*sp*q,C[1]+Math.sin(an)*sp*q+9*q-12*q*q,C[2]+6+vz*q);NO.rotation.set(q*6+i,q*5+i,i);NO.scale.setScalar(.35+1.5*Math.pow(rnd(i+26),3));NO.updateMatrix();s.rk.setMatrixAt(i,NO.matrix)}s.rk.instanceMatrix.needsUpdate=true}}},
   {from:v3([1.0,1.75,6.4],[.75,1.95,7.4],E1(UU(q,0,1.2))),to:v3([-.35,6.6,-14],[-.4,5.2,-14],E1(UU(q,.2,1.8))),fov:66,shake:on?1.3*Math.exp(-q*2.4)+(land>0?.45*Math.exp(-land*3):0):.05,rays:op?.42:.14,exp:op?1.02+.5*Math.exp(-q*5):1.12});
  if(tt>=0&&tt<.067)flashInv();else if(tt>=.067&&tt<.10)white(1);else if(tt>=.10&&tt<.167)flashInv();else if(tt>=.167&&tt<st+.30)white(.92*(1-UU(tt,st,st+.30)))},
 // peace. Two feet
 feet(t,a,b){const k=UU(t,a,b);world(t,{blk:0,sky:1,fish:'off',b:{face:'nap',aL:[1.45,-.05]},g:{x:-1.0,z:-66,y:-3.2+.3*Math.sin(t*2.4),rx:-1.52,legs:1.5,p:{aL:[2.6,.9],aR:[2.6,.9]},eye:0},gl:680,glp:[12,16,-44],glc:'#ffb060',amp:.8,fx:(s,P)=>{for(let i=0;i<26;i++){const p=((t*.35+rnd(i))%1),an=rnd(i+4)*TAU;P.put(-1+Math.cos(an)*13,1+6*p,-86+Math.sin(an)*9,6+7*p,[1.0,.80,.58],.26*Math.sin(p*PI)*(1-.5*k))}}},{from:v3([.85,1.62,5.6],[.7,1.55,5.0],k),to:v3([-.35,3.5,-14],[-.35,3.3,-14],k),fov:60})},
 // the fish comes back, cooked
 fish(t,a,b){const l=a+.55,dn=UU(t,a+.12,l),k=UU(t,a,b),ld=t>=l,h=ld?Math.exp(-(t-l)*7)*Math.cos((t-l)*22):0,sl=t>a+1.62;const tk=t>a+.95&&t<a+1.32;world(t,{blk:0,sky:1,nomir:1,b:{face:sl?'nap':t<l+.1?'half2':'oneeye',aL:[1.42-.10*h,-.05],head:[sl?lerp(-.02,.2,ease(t,a+1.62,a+2)):-.04,.06,.03],talk:tk?.35+.5*Math.abs(Math.sin(t*17)):0,noblink:1},fish:ld?'on':[FT0[0]-.02,FT0[1]+.05+5.4*(1-dn*dn),FT0[2]+.03,0,BRY-PI/2+7*(1-dn),4*(1-dn)],fx:(s,P)=>{if(ld)for(let i=0;i<12;i++){const p=((t-l)*.7+i/12)%1;P.put(FT0[0]+.1*Math.sin(i*3+t),FT0[1]+.1+p*.75,FT0[2],.12+.34*p,[1.0,.82,.62],.34*Math.sin(p*PI)*Math.min(1,(t-l)*4))}}},{from:v3([.10,1.75,-3.9],[.02,1.72,-3.55],k),to:v3([.24,1.20,.0],[.22,1.22,.0],k),fov:49,ap:.12,focusAt:HD,exp:.92})}};
EXP.half2={e:'half',b:.4,m:'flat'};
function cuts(){const C=[[0,'rise'],[2.4,'giant'],[4.1,'eye'],[6.3,'fist'],[7.3,'flick'],[8.55,'hit'],[11.8,'feet'],[13.4,'fish']];return C.map(([s,f],i)=>{const e=C[i+1]?C[i+1][0]:END;return[s,t=>A[f](t,s,e),{vig:0}]})}
