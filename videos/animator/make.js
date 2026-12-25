// node make.js OUTDIR            full video frames (30 fps) -> OUTDIR/silent.mp4
// node make.js OUTDIR 1.5 8.2    just those moments, as PNG stills
const {chromium}=require('playwright'),fs=require('fs'),{execFileSync}=require('child_process');
(async()=>{const [out,...stills]=process.argv.slice(2),FPS=30,END=15,N=FPS*END,WORK=4;
 const words=JSON.parse(fs.readFileSync(out+'/words.json')).filter(w=>w.line<5);   // the title card shows the last line
 const b=await chromium.launch(),open=async()=>{const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/scene.html');await p.evaluate(()=>window.ready);return p};
 const shot=async(p,t,type)=>Buffer.from((await p.evaluate(([t,w,ty])=>{render(t,w);return document.getElementById('c').toDataURL(ty,.95)},[t,words,type])).split(',')[1],'base64');
 if(stills.length){const p=await open();for(const s of stills)fs.writeFileSync(`${out}/still_${s}.png`,await shot(p,+s,'image/png'))}
 else{fs.mkdirSync(out+'/f',{recursive:true});await Promise.all([...Array(WORK).keys()].map(async k=>{const p=await open();for(let i=k;i<N;i+=WORK)fs.writeFileSync(`${out}/f/${String(i).padStart(5,'0')}.jpg`,await shot(p,i/FPS,'image/jpeg'))}));
  execFileSync('ffmpeg',['-v','error','-y','-framerate',FPS,'-i',out+'/f/%05d.jpg','-c:v','libx264','-crf','17','-preset','fast','-pix_fmt','yuv420p',out+'/silent.mp4'])}
 await b.close()})();
