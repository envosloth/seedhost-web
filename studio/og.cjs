// Social preview card (Discord, X, iMessage link previews): node studio/og.cjs -> og.png (1200x630)
const {chromium}=require('C:/Users/angel/seedhost/node_modules/playwright'),path=require('node:path'),{pathToFileURL}=require('node:url');
const root=path.resolve(__dirname,'..'),u=f=>pathToFileURL(path.join(root,f)).href;
const html=`<!doctype html><html><head><style>
@font-face{font-family:Manrope;src:url('${u('manrope.woff2')}') format('woff2');font-weight:400 800}
*{box-sizing:border-box}html,body{margin:0;width:1200px;height:630px;overflow:hidden;background:#0b100f;font-family:Manrope;color:#f2f8f5}
.glow{position:absolute;inset:0;background:radial-gradient(900px 520px at 88% 30%,#4de09426,transparent 60%),radial-gradient(700px 400px at 0% 100%,#62a8ff14,transparent 70%)}
.copy{position:absolute;left:72px;top:0;bottom:0;width:470px;display:flex;flex-direction:column;justify-content:center;gap:22px}
.brand{display:flex;align-items:center;gap:14px;font-size:30px;font-weight:800;letter-spacing:-.02em}.brand img{width:52px;height:52px}
h1{margin:0;font-size:62px;line-height:1.02;font-weight:800;letter-spacing:-.04em}h1 span{color:#5fe3a1}
p{margin:0;font-size:24px;line-height:1.35;color:#aebdb7;font-weight:550}
.tag{display:inline-flex;gap:10px;font-size:18px;font-weight:700;color:#cfe9dc}.tag b{padding:8px 14px;border:1px solid #ffffff26;border-radius:99px;font-weight:700}
.shot{position:absolute;left:590px;top:92px;width:760px;border-radius:18px;border:1px solid #d6ffea2e;box-shadow:0 30px 80px #000c}
</style></head><body><div class="glow"></div>
<img class="shot" src="${u('app2.webp')}">
<div class="copy"><div class="brand"><img src="${u('seed.png')}">SeedHost</div>
<h1>One world.<br><span>Multiple hosts.</span></h1>
<p>Take turns hosting the same Minecraft world with friends, from your own PCs.</p>
<div class="tag"><b>Free</b><b>Open source</b><b>Windows · Linux</b></div></div></body></html>`;
(async()=>{const b=await chromium.launch({args:['--allow-file-access-from-files']});try{
 const p=await b.newPage({viewport:{width:1200,height:630}});const page=path.join(__dirname,'og-card.html');require('node:fs').writeFileSync(page,html);await p.goto(pathToFileURL(page).href);await p.evaluate(()=>document.fonts.ready);
 await p.screenshot({path:path.join(root,'og.png')});console.log('og.png written')}finally{await b.close()}})().catch(e=>{console.error(e);process.exitCode=1});
