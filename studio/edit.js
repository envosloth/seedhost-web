async function setup(){
 const cv=document.querySelector('canvas'),c=cv.getContext('2d',{alpha:false,willReadFrequently:true}),W=1280,H=720,S=cv.width/W;
 const image=async src=>{let i=new Image;i.src=src;await i.decode();return i};
 const font=await new FontFace('Manrope','url(../manrope.woff2)',{weight:'400 800'}).load();document.fonts.add(font);const logo=await image('../seed.png');
 const names=['talk','host','stopHover','stopDown','saving','copy','sending','done','group','waiting','ready','startHover','startDown','launch','boot','live','after'];const plates={},spins={};
 for(const k of names){let img=await image('plates/'+k+'.png');let crop=document.createElement('canvas');crop.width=3*975;crop.height=3*(k==='group'?340:k==='talk'?450:374);let ctx=crop.getContext('2d');ctx.drawImage(img,-3*205,k==='group'?-1380:0);plates[k]=crop}
 for(const key of ['saving','boot'])spins[key]=await Promise.all(Array.from({length:30},(_,i)=>image(`plates/${key}-${i}.png`)));
 const light='#f2f8f5',accent='#60e4a4';let t;
 function clip(x){return Math.max(0,Math.min(1,x))}const smooth=x=>x*x*x*(10+x*(-15+x*6)),e=(a,b)=>smooth(clip((t-a)/(b-a))),mix=(a,b,x)=>a+(b-a)*x;
 function save(fn){c.save();fn();c.restore()}
 function fade(alpha,fn){if(alpha>0)save(()=>{c.globalAlpha*=alpha;fn()})}
 function type(s,x,y,z,weight,color,spacing=-.045){c.font=weight+' '+z+'px Manrope';c.fillStyle=color;c.letterSpacing=z*spacing+'px';c.fillText(s,x,y);return c.measureText(s).width}
 function grade(x,y,u,v,colors,X=0,Y=0,w=W,h=H){let g=c.createLinearGradient(x,y,u,v);for(const [p,col] of colors)g.addColorStop(p,col);c.fillStyle=g;c.fillRect(X,Y,w,h)}
 function mask(x,y,w,h,r=0){c.beginPath();c.roundRect(x,y,w,h,r);c.clip()}
 function glow(x,y,r,color){let g=c.createRadialGradient(x,y,0,x,y,r);g.addColorStop(0,color);g.addColorStop(1,'#0b100f00');c.fillStyle=g;c.fillRect(x-r,y-r,2*r,2*r)}
 function cursor(x,y,d){save(()=>{c.translate(x,y);c.scale(1-.14*d,1-.14*d);const path=new Path2D('M0 0L4 34Q4.5 36 6 34L13 26L19 39Q20 41 22 40L26 38Q28 37 27 35L21 23L32 23Q35 23 32 20L2 -1Q0 -2 0 0Z');c.fillStyle='#fafbfa';c.lineWidth=2.3;c.strokeStyle='#0b0f0e';c.shadowColor='#000b';c.shadowBlur=6*S;c.shadowOffsetY=4;c.stroke(path);c.fill(path)})}
 const titles=[
 [0,4.37,'Maya has to go.',''],[4.32,9.72,'She stops ','the server.'],[9.72,13.9,'SeedHost saves ','their world.'],[13.9,17.9,'An always-on device ','keeps the save.'],[17.9,20.55,'On Theo’s PC.',''],[20.55,25.7,'Theo starts ','the same world.'],[25.7,28.75,'Now ','Theo’s hosting.'],[28.75,32.45,'Everyone rejoins ','at the same address.']];
 function heading(){for(const [a,b,first,last] of titles){if(t<a-.1||t>b+.1)continue;const u=a===0?1:e(a-.09,a+.49),v=e(b-.37,b+.02);save(()=>{c.globalAlpha=u*(1-v);c.translate(0,19*(1-u)-19*v);let sz=first.length+last.length>32?55:67;const w=type(first,87,149,sz,760,light);type(last,87+w,149,sz,760,accent)})}}
 function plate(k,x,y,z,left=234,top=50){const r=plates[k],isGroup=k==='group';save(()=>{c.translate(x,y);c.scale(z,z);c.translate(-left,-top);c.drawImage(r,205,isGroup?460:0,r.width/3,r.height/3);
 if(['saving','copy','sending','launch','boot'].includes(k)){let boot=k==='boot'||k==='launch',i=Math.floor((t-(boot?22.85:9.65))*40)%30;save(()=>{const dx=boot?466:463;c.beginPath();c.arc(dx+10,99,9.2,0,Math.PI*2);c.clip();c.drawImage(spins[boot?'boot':'saving'][Math.max(0,i)],dx,89,20,20)})}
 if(k==='talk'){
 // Let each new console message arrive on its own beat.
 c.fillStyle='#080a0a';if(t<1.78)c.fillRect(275,351,610,23);
 if(t<.28)c.fillRect(275,330,610,21);
 }
 });}
 function take(){let k='talk',x=87,y=229,z=2.13,L=234,U=50;
 const move=e(3.65,5.03),push=e(5.5,9.18),settle=e(9.65,10.72),pack=e(13.32,14.32),change=e(17.38,18.4),takeover=e(20.12,21.75),pull=e(22.85,23.66),reveal=e(25.56,27.55),result=e(28.16,29.48);
 if(t<13.99){
 k=t<4.57?'talk':t<9.02?'host':t<9.515?'stopHover':t<9.65?'stopDown':t<10.64?'saving':t<11.38?'copy':t<12.98?'sending':'done';
 z=mix(3.49+.055*t,2.08,move)+.96*push-.904*settle-.14*e(11.7,13.4);U=mix(286,50,move);L=mix(437,234,move);x-=push*15; y+=50*(1-move)+31*push-29*settle;
 }else if(t<17.96){k='group';L=256;U=471;z=2.01+.108*e(14,18);y=221-156*e(14.37,16.36)}
 else if(t<28.77){k=t<22.28?'ready':t<22.72?'startHover':t<22.85?'startDown':t<23.82?'launch':t<25.8?'boot':'live';z=1.95+.2*e(17.9,20.59)+.24*takeover+.145*pull-.89*reveal;y+=30*takeover-16*pull-36*reveal;x-=15*takeover;}
 else{k='after';z=2.31+.17*e(29.1,32.35);U=50+3*e(29.4,32.15);y=226}
 let cut=0,dir=1;if(t>=13.3&&t<17){dir=t<13.99?1:-1;cut=t<13.99?pack:1-pack}else if(t>=17&&t<19){dir=t<17.96?1:-1;cut=t<17.96?change:1-change}else if(t>=28.12){dir=t<28.77?1:-1;cut=t<28.77?result:1-result}
 const end=e(32,32.94);x+=dir*-96*cut;y+=end*88;let opacity=(1-smooth(clip(cut*1.6)))*(1-end);
 fade(opacity,()=>{save(()=>{
 // A single large crop of the desktop. Dim the navigation below the action, never redraw the controls.
 const top=k==='group'?213:y;
 let border=()=>{c.beginPath();c.roundRect(x,top,1490,630,24)};border();c.shadowColor='#0007';c.shadowBlur=48*S;c.fillStyle='#0b0d0c';c.fill();c.shadowBlur=0;save(()=>{
 c.clip();plate(k,x,y,z,L,U);
 if(k==='talk'&&move<.95)fade(1-e(3.68,4.49),()=>{grade(x+203,0,x+217,0,[[0,'#080a0a'],[1,'#080a0a00']]);grade(0,top,0,top+70,[[0,'#0b0d0c'],[1,'#0b0d0c00']])})
 if(k==='group'){grade(0,top,0,top+70,[[0,'#101514'],[1,'#10151400']])}
 const focus= (k==='talk'?mix(y+(368-U)*z,y+(120-U)*z,move):k==='group'?560:k==='after'||k==='waiting'?y+(185-U)*z:k==='host'||k==='live'||k.includes('stop')?y+(120-U)*z:y+(162-U)*z);
 let dim=Math.min(555,focus+16);if(k==='live')dim=528;if(k==='ready'||k.startsWith('start'))dim=y+95*z;
 grade(0,dim,0,Math.max(dim+90,700),[[0,'#0b100f00'],[.38,'#0b100fb0'],[1,'#0b100f']]);
 grade(1114,0,1280,0,[[0,'#0b100f00'],[1,'#0b100fc9']]);
 });border();c.strokeStyle='#d6ffea30';c.lineWidth=1.4;c.stroke();grade(0,589,0,708,[[0,'#0b100f00'],[1,'#0b100f']]);
 });
 for(const [click,start] of [[9.65,7.38],[22.85,20.92]]){if(t<start||t>click+.59)continue;const a=e(start,click-.57),b=e(click+.06,click+.58),d=e(click-.155,click-.055)-e(click,click+.14);
 fade(e(start,start+.24)*(1-b),()=>cursor(x+(527-L)*z+167*(1-a)-55*Math.sin(Math.PI*a)+36*b,y+(109-U)*z+246*(1-a)+68*b,d))}
 });}
 function endmark(){const a=e(32.33,33.26);fade(a,()=>save(()=>{c.translate(0,(1-a)*38);c.drawImage(logo,507,265,54,54);type('SeedHost',574,307,44,800,light);let z=65,s='One world. ',s2='Multiple hosts.';c.font='760 '+z+'px Manrope';c.letterSpacing=-.045*z+'px';let x=640-c.measureText(s+s2).width/2;let w=type(s,x,417,z,760,light);type(s2,x+w,417,z,760,accent)}))}
 window.draw=t0=>{t=t0;c.setTransform(S,0,0,S,0,0);c.fillStyle='#0b100f';c.fillRect(0,0,W,H);if(!window.BG){glow(382+90*Math.sin(.5*t),160,750,'#1c382e88');glow(1230,102,490,'#1e404535')}if(window.BG){c.save();c.translate(window.BG.x,window.BG.y);c.scale(window.BG.s,window.BG.s);c.beginPath();c.rect(0,0,W,H);c.clip();take();c.restore();const fin=1-e(0,.8);if(fin>0){c.fillStyle='#0b100f';c.globalAlpha=fin;c.fillRect(0,0,W,H);c.globalAlpha=1}}else{take();heading();endmark()}return cv.toDataURL('image/png').split(',')[1]}
}
