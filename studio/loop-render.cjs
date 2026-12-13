// Renders the download-page background loop: node loop-render.cjs wide|narrow [--full]
const fs=require('fs'),path=require('path'),{pathToFileURL}=require('url'),{chromium}=require('C:/Users/angel/seedhost/node_modules/playwright'),{spawn}=require('child_process'),{once}=require('events');
process.chdir(__dirname);
const tmp='C:/Users/angel/AppData/Local/hermes/cache/scratch/SHtake2/',layout=process.argv[2],full=process.argv.includes('--full'),rate=30;
if(!['wide','narrow'].includes(layout))throw Error('usage: loop-render.cjs wide|narrow [--full]');
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});try{
 const p=await b.newPage();p.on('pageerror',e=>{throw e});await p.goto(pathToFileURL(path.resolve('loop.js')).href);
 await p.evaluate(s=>document.body.innerHTML=`<canvas width=${1280*s} height=${720*s}></canvas>`,full?1.25:0.625);
 await p.evaluate(l=>{window.LAYOUT=l},layout);await p.addScriptTag({path:'loop.js'});await p.evaluate(()=>setup());
 const LEN=await p.evaluate(()=>window.LEN),frame=async t=>Buffer.from(await p.evaluate(t=>window.draw(t),t),'base64');
 if(!full){const times=[0.4,1.6,2.95,3.45,4.6,6.0,7.5,9.2,10.25,10.7,12.0,13.5,14.5,16.0,18.5,20.5,22.35,23.6,26.0,28.5];
  for(const [i,tt] of times.entries())fs.writeFileSync(`${tmp}loop-${layout}${String(i).padStart(2,'0')}.png`,await frame(tt));console.log('Draft',times.length);return}
 const out='loop-'+layout+'.mp4';
 const proc=spawn('ffmpeg',['-y','-v','error','-framerate',''+rate,'-f','image2pipe','-c:v','png','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv,format=yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709','-c:v','libx264','-threads','8','-crf','22','-preset','slow','-tune','animation','-g','60','-an','-movflags','+faststart',out],{stdio:['pipe','inherit','inherit']});
 const done=once(proc,'close');const n=Math.round(LEN*rate);
 for(let i=0;i<n;i++){const buf=await frame(i/rate);if(!proc.stdin.write(buf))await once(proc.stdin,'drain');if(i===rate*12)fs.writeFileSync(`${tmp}loop-poster-${layout}.png`,buf)}
 proc.stdin.end();const [rc]=await done;if(rc)throw Error('ffmpeg '+rc);console.log(out,'frames',n);
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
