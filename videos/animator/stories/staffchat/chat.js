// Each row: [line id or null, sender, text, seconds after the line starts]. A 'new' row clears the box.
const ROWS=[['a1','Mr Harris','Welcome! You must be the new teacher 😊'],['a2','me','yes'],['a2','me','definitely',1.25],['a3','Miss Cole','Thank god. Can you take 9B tomorrow?'],['a4','me',"what's wrong with 9B"],['a5','Mr Harris','Everything.'],['a6','new'],['a6','Miss Cole','Especially Jake.'],['a7','me','what did jake do'],['a8','Mr Harris','He ate a glue stick.'],['a9','me','that was ONE time'],['b1','Miss Cole','What?'],['b2','Mr Harris','Jake?'],['b3','new'],['b3','me',"who's jake"],['b4','Mr Harris','DETENTION. TOMORROW.'],['b5','me',"can't 😎"],['b5','me',"i'm teaching 9B",.62]];
const PEOPLE={'Mr Harris':['#e2894a','H'],'Miss Cole':['#b06ad8','C']},FT=(w,s)=>`${w} ${s}px Inter,"Noto Color Emoji",sans-serif`;
const WX=110,WW=860,TOPY=270,FS=45,LH=57;
function wrap(s,max){const o=[];let l='';s.split(' ').forEach(w=>{const n=l?l+' '+w:w;if(g.measureText(n).width>max&&l){o.push(l);l=w}else l=n});o.push(l);return o}
function chat(t){const at0=r=>L[r[0]].s+(r[3]||0)-.06;let vis=[];for(const r of ROWS){if(at0(r)>t)break;if(r[1]==='new')vis=[];else vis.push(r)}const first=!vis.length||vis[0]===ROWS[0];
 const nx=ROWS.find(r=>at0(r)>t&&r[1]!=='new'),typing=(t>L.a9.e+.3&&t<L.b1.s-.06)?'Miss Cole':t>L.b1.e+.12&&t<L.b2.s-.06?'Mr Harris':null;
 const items=[];if(first)items.push({sys:1,k:1,h:58});let prev=null;
 vis.forEach(r=>{g.font=FT(500,FS);const me=r[1]==='me',ls=wrap(r[2],WW*(me?.68:.62)),w=Math.max(...ls.map(l=>g.measureText(l).width))+64,nm=!me&&prev!==r[1];items.push({me,ls,w,nm,who:r[1],k:ease(t,at0(r),at0(r)+.13),bh:ls.length*LH+34,h:ls.length*LH+34+(nm?44:0)+(prev===r[1]?8:20)});prev=r[1]});
 if(typing)items.push({who:typing,typing:1,nm:prev!==typing,k:1,bh:82,w:150,h:82+(prev!==typing?44:0)+20});
 const HD=150,need=items.reduce((a,b)=>a+b.h*b.k,0),HH=HD+need+30;g.save();g.shadowColor='#000000a0';g.shadowBlur=40;g.beginPath();g.roundRect(WX,TOPY,WW,HH,26);g.fillStyle='#000';g.fill();g.shadowBlur=0;g.clip();
 g.fillStyle='#17171a';g.fillRect(WX,TOPY,WW,HD);g.fillStyle='#2b2b30';g.fillRect(WX,TOPY+HD-2,WW,2);line(P(`M${WX+50},${TOPY+54}l-20,21l20,21`),'#3b9bff',7);[[-34,'#e2894a','H'],[34,'#b06ad8','C']].forEach(([d,c,l])=>{fill(ell(540+d,TOPY+52,36,36),'#17171a');fill(ell(540+d,TOPY+52,32,32),c);g.fillStyle='#fff';g.font=FT(700,32);g.textAlign='center';g.fillText(l,540+d,TOPY+64)});
 g.fillStyle='#fff';g.font=FT(600,32);g.fillText('Teachers ONLY 🤫',540,TOPY+130);
 let y=TOPY+HD+8;for(const r of items){if(r.sys){g.fillStyle='#8e8e96';g.font=FT(500,30);g.textAlign='center';g.fillText('Mr Harris added you to the group',540,y+40);y+=r.h;continue}
  const top=y+r.h-r.bh;if(r.nm){g.globalAlpha=r.k;g.fillStyle=PEOPLE[r.who][0];g.font=FT(600,30);g.textAlign='left';g.fillText(r.who,WX+122,top-14);g.globalAlpha=1}
  if(!r.me){const by=top+r.bh-34;g.globalAlpha=r.k;fill(ell(WX+60,by,32,32),PEOPLE[r.who][0]);g.fillStyle='#fff';g.font=FT(700,32);g.textAlign='center';g.fillText(PEOPLE[r.who][1],WX+60,by+12);g.globalAlpha=1}
  const x=r.me?WX+WW-32-r.w:WX+104;at(r.me?x+r.w:x,top+r.bh,Math.max(.01,lerp(.6,1,r.k)),0,()=>{g.globalAlpha=r.k;const a=r.me?-r.w:0,c=r.me?'#1f8bff':'#2c2c31';g.beginPath();g.roundRect(a,-r.bh,r.w,r.bh,38);g.fillStyle=c;g.fill();fill(P(r.me?'M-30,-44Q-6,-10 12,0Q-22,4 -48,-8Z':'M30,-44Q6,-10 -12,0Q22,4 48,-8Z'),c);
   if(r.typing)for(let q=0;q<3;q++){g.globalAlpha=.35+.65*Math.max(0,Math.sin(t*8-q*.9));fill(ell(42+q*33,-41,11,11),'#d0d0d8')}else{g.fillStyle='#fff';g.font=FT(500,FS);g.textAlign='left';r.ls.forEach((l,i)=>g.fillText(l,a+32,-r.bh+17+LH*(i+.76)))}g.globalAlpha=1});y+=r.h*r.k}
 g.restore()}
// OVER: only the chat, on a clear background, to lay over real gameplay footage
const OVER=new URLSearchParams(location.search).get('over');
function s1(t){if(OVER)g.clearRect(0,0,W,H);else run(t+20.2,0,.35);chat(t)}
window.post=()=>{};
function cuts(){return [[0,s1,{vig:0}]]}
