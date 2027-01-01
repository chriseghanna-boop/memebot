// quick look at the beasts and places
window.cuts=()=>{const v=(set,f,to,fov,fn,sky=SKY.day,o={})=>t=>{const S={sc,pose(){fx0();ALLP.forEach(p=>{p.r.visible=false;if(p.cm)p.cm.visible=false});PROPS.forEach(p=>p.visible=false);for(const k in SETS)SETS[k].visible=k===set;RST.visible=DOOR.visible=STG.visible=false;ROOM.visible&&(RHO.visible=false);light([-.45,.62,.6],3.3,'#ffeccc',[to[0],0,0],14);stone('SSS',1);door(1);fn&&fn(1)},cam:()=>({sky,env:1,exp:1.1,sat:1.18,con:.24,tint:[.01,.01,.035],bloom:.13,ao:.8,aoR:.5,fog:.0,from:f,to,fov,hand:0,...o}),track:()=>[]};take(S,1)};
const show=(p,x,z,ry=0)=>{const q={keys:[{t:0,x,z,ry}]};p.r.visible=true;if(p.cm)p.cm.visible=true;p.GR=p.GR||perform(p,1,q);replay(p,p.GR,.8)};
const L=[v('plz',[3,2.2,15],[0,6.5,-10],52,()=>{RST.visible=true;show(CS.jake,0,2,PI);KID.forEach((k,i)=>show(k,(i-3.5)*1.9+(i>3?1.5:-1.5),1-Math.abs(i-3.5)*.5,0))}),
v('plz',[1.5,2.2,10],[0,3.4,0],50,()=>{dragon(1,{x:-.5,z:-1,ry:.3,jaw:1,up:.6});show(CS.tyler,2.6,2,-.2)}),
v('plz',[0,1.4,13],[0,13,-20],66,()=>{monster(1,{jaw:1});marm(0,[-11,16,-46],[-20,28,-18],[-5,0,-5],.2);marm(1,[11,16,-46],[22,22,-26],[12,13,-14],-.2)},SKY.dark,{env:.9}),
v('plz',[0,1.1,5.2],[0,.55,0],40,()=>{CRT.forEach((c,i)=>{c.visible=true;c.position.set((i-2.5)*.95,0,-(i%2)*.5)});DOG.visible=true;DOG.position.set(.2,0,-1.9)}),
v('bri',[0,3.5,15],[0,1,0],60,()=>{bridge(u=>[lerp(-9,9,u),-1.0*4*u*(1-u)]);show(CS.tyler,0,0,PI/2)}),
v('room',[.2,2.3,6.5],[0,1.6,0],52,()=>{CAN.f.visible=true;light([.3,.8,.7],.5,'#8a9aff',[0,0,0],7,.5);PT.color.set('#ffb060');PT.position.set(0,2,.9);PT.intensity=14;show(CS.jake,-1.5,-.2,.5)},SKY.night,{env:.4}),
v('cant',[0,2.4,8],[0,2,0],50,()=>{show(CS.jake,0,-.4,0)}),
v('hall',[0,2,7],[0,4.5,-8],60,()=>{light([.0,1,.25],2.2,'#a8b8ff',[0,0,-3],8,.15);show(CS.ryan,0,-2.2,0)},SKY.hole,{env:.15}),
v('plz',[1,2,9],[0,3.4,-4],52,()=>{DOOR.visible=true;show(CS.mask,2.9,-5.5,-.1)}),
v('plz',[0,2.5,10],[0,3,-3],52,()=>{STG.visible=true;STG.draw();TRJ.visible=true;show(CS.jake,0,-2.4,0)})];return L.map((f,i)=>[i,f,{vig:0}])};
