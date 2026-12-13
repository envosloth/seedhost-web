const {chromium}=require('C:/Users/angel/seedhost/node_modules/playwright'),{pathToFileURL}=require('node:url');
(async()=>{const b=await chromium.launch();const p=await b.newPage({viewport:{width:390,height:844},reducedMotion:'reduce'});await p.goto(pathToFileURL(__dirname+'/../index.html').href);await p.evaluate(()=>document.fonts.ready);
await p.locator('#features').scrollIntoViewIfNeeded();await p.waitForTimeout(800);
console.log(await p.evaluate(()=>{const o=document.querySelector('.panel.open');return [o.id,o.getBoundingClientRect().height,o.firstElementChild.scrollHeight,document.querySelector('#capture').alt.slice(0,30),getComputedStyle(document.querySelector('.tabs')).minHeight]}));
await p.screenshot({path:'C:/Users/angel/AppData/Local/hermes/cache/scratch/sh-settle390.png'});await b.close()})()
