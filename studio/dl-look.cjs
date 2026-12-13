const {chromium}=require('C:/Users/angel/seedhost/node_modules/playwright'),{pathToFileURL}=require('node:url');
const out='C:/Users/angel/AppData/Local/hermes/cache/scratch/dlv-';
(async()=>{const b=await chromium.launch();try{
 for(const [w,h,t] of [[1440,900,3.45],[1920,1080,12.3],[1280,720,24],[1366,768,18.6],[1200,860,3.45],[1024,900,12.3],[390,844,24],[390,844,3.45]]){
  const p=await b.newPage({viewport:{width:w,height:h}});await p.goto(pathToFileURL(__dirname+'/../download.html').href);await p.evaluate(()=>document.fonts.ready);
  const v=p.locator('.bgfilm video');await p.waitForFunction(()=>document.querySelector('.bgfilm video').readyState>=2);
  await v.evaluate((v,t)=>{v.pause();v.currentTime=t},t);await p.waitForFunction(()=>!document.querySelector('.bgfilm video').seeking);await p.waitForTimeout(200);
  const f=`${out}${w}x${h}-${t}.png`;await p.screenshot({path:f});
  const r=await p.evaluate(()=>{const v=document.querySelector('.bgfilm video').getBoundingClientRect(),c=document.querySelector('.platforms').getBoundingClientRect();return [Math.round(v.left),Math.round(v.top),Math.round(v.width),Math.round(v.height),'cards',Math.round(c.top),Math.round(c.bottom)]});
  console.log(w,h,t,r.join(' '));await p.close()}
}finally{await b.close()}})();
