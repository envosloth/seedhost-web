// Screenshots both pages at five widths into $OUT (default: <temp folder>/sh-view*.png) for a visual review.
const {chromium}=require('playwright'),{pathToFileURL}=require('node:url'),assert=require('node:assert/strict'),path=require('node:path'),os=require('node:os');
const dir=process.env.OUT||path.join(os.tmpdir(),'sh-view');
(async()=>{const b=await chromium.launch(process.env.PW_CHANNEL?{channel:process.env.PW_CHANNEL}:{});try{
 for(const width of [1440,1024,768,390,320]){const p=await b.newPage({viewport:{width,height:900}});p.setDefaultTimeout(4000);p.on('console',m=>console.log(m.type(),m.text().slice(0,100)));
  await p.goto(process.env.SITE?process.env.SITE+'/':pathToFileURL(__dirname+'/index.html').href);await p.evaluate(()=>document.fonts.ready);await p.screenshot({path:dir+width+'.png'});
  if(width<=810){await p.click('.menu');await p.click('nav a[href="#features"]');assert.equal(await p.locator('#nav').isVisible(),false)}
  for(const i of [1,2,0]){await p.locator('.tab').nth(i).click();await p.waitForFunction(()=>document.querySelector('#capture').naturalWidth>0);await p.click('.shot');assert.ok(await p.isVisible('#zoom img'));await p.click('#zoom .close')}
  await p.locator('#features').screenshot({path:dir+'feat'+width+'.png'});
  await p.click('#get');await p.waitForURL(/\/download(\.html)?$/);await p.evaluate(()=>document.fonts.ready);
  const v=p.locator('.bgfilm video');for(const t of [11.5,22.8]){await v.evaluate((v,t)=>{v.pause();v.currentTime=t},t);await p.waitForFunction(()=>!document.querySelector('.bgfilm video').seeking);await p.waitForTimeout(150);await p.screenshot({path:`${dir}dl${width}-${Math.round(t)}.png`})}
  await p.screenshot({path:dir+'dlfull'+width+'.png',fullPage:true});
  console.log(width,await p.evaluate(()=>[document.fonts.check('800 24px Manrope'),document.documentElement.scrollWidth-innerWidth,[...document.querySelectorAll('.osc')].map(c=>c.id+(c.classList.contains('mine')?'*':'')).join(' ')]));await p.close()}
}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
