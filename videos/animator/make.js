// node make.js STORY OUTDIR            full video frames (30 fps, or 24 for 3D stories) -> OUTDIR/silent.mp4
// node make.js STORY OUTDIR 1.5 8.2    just those moments (seconds), as PNG stills
const {chromium}=require('playwright'),fs=require('fs'),{execFileSync}=require('child_process');
(async()=>{const [story,out,...stills]=process.argv.slice(2),D3=fs.readFileSync(`${__dirname}/stories/${story}/scenes.js`,'utf8').includes('THREE'),FPS=D3&&!fs.readFileSync(`${__dirname}/stories/${story}/scenes.js`,'utf8').includes('SMOOTH30')?24:30,WORK=4,T=JSON.parse(fs.readFileSync(out+'/timing.json')),N=Math.round(FPS*T.end);
 const words=T.words;
 const bs=[],open=async()=>{const b=await chromium.launch(D3?{args:['--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']}:{});bs.push(b);const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>{console.error(e);process.exit(1)});await p.goto('file://'+__dirname+'/scene.html?story='+story+(D3?'&d3=1':''));await p.evaluate(T=>{setup(T.lines,T.end);return window.ready},T);return p};
 const shot=async(p,t,type)=>Buffer.from((await p.evaluate(([t,w,ty])=>{render(t,w);return document.getElementById('c').toDataURL(ty,.95)},[t,words,type])).split(',')[1],'base64');
 if(stills.length){const p=await open();for(const s of stills)fs.writeFileSync(`${out}/still_${s}.png`,await shot(p,+s,'image/png'))}
 else{fs.mkdirSync(out+'/f',{recursive:true});await Promise.all([...Array(WORK).keys()].map(async k=>{const p=await open();for(let i=k;i<N;i+=WORK)fs.writeFileSync(`${out}/f/${String(i).padStart(5,'0')}.jpg`,await shot(p,i/FPS,'image/jpeg'))}));
  execFileSync('ffmpeg',['-v','error','-y','-framerate',FPS,'-i',out+'/f/%05d.jpg','-c:v','libx264','-crf','23','-preset','fast','-maxrate','7M','-bufsize','14M','-pix_fmt','yuv420p',out+'/silent.mp4'])}
 await Promise.all(bs.map(b=>b.close()))})();
