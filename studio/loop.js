// Background loop for the download page: one calm, fully framed app window per step,
// labelled with whose PC it is, captioned in the video itself.
async function setup(){
 const cv=document.querySelector('canvas'),c=cv.getContext('2d',{alpha:false}),W=1280,H=720,S=cv.width/W;
 const image=async src=>{const i=new Image;i.src=src;await i.decode();return i};
 const font=await new FontFace('Manrope','url(../manrope.woff2)',{weight:'400 800'}).load();document.fonts.add(font);
 // Region of the real app window shown in the card (window px): everything right of the sidebar, header to overview facts.
 const X0=232,CW=948,CH=330;
 const names=['host','stopHover','stopDown','saving','copy','sending','done','ready','startHover','startDown','launch','boot','live','after'];
 const plates={};
 for(const k of names){const img=await image('plates/'+k+'.png');const r=document.createElement('canvas');r.width=3*CW;r.height=3*CH;r.getContext('2d').drawImage(img,-3*X0,0);plates[k]=r}
 const spins={};for(const key of ['saving','boot'])spins[key]=await Promise.all(Array.from({length:30},(_,i)=>image(`plates/${key}-${i}.png`)));
 const narrow=window.LAYOUT==='narrow';
 const L=narrow?{x:56,w:1168,seg:50,segH:6,gap:12,chip:72,chipH:44,chipFont:28,title:182,titleSize:58,sub:230,subSize:36,card:260,radius:22,subColor:'#c3d1cb'}
               :{x:580,w:670,seg:152,segH:4,gap:8,chip:174,chipH:34,chipFont:19,title:252,titleSize:34,sub:286,subSize:19,card:314,radius:14,subColor:'#aebdb7'};
 const k=L.w/CW,cardH=CH*k;
 if(L.x+L.w>W-30||L.card+cardH>H-30)throw Error('loop layout leaves the frame');
 const LEN=29,bg='#0b100f',light='#f2f8f5',mint='#5fe3a1';
 let t=0;
 const clip=x=>Math.max(0,Math.min(1,x)),smooth=x=>x*x*x*(10+x*(-15+x*6)),e=(a,b)=>smooth(clip((t-a)/(b-a))),mix=(a,b,x)=>a+(b-a)*x;
 const save=fn=>{c.save();fn();c.restore()};
 // ---- Story ----
 const steps=[[0,3.9],[3.9,10.0],[10.0,17.4],[17.4,28.2]];
 const captions=[
  [0,3.9,'Maya stops the server.','She’s been hosting Mossy Hollow.'],
  [3.9,10.0,'SeedHost saves the world.','Then sends it to the group.'],
  [10.0,17.4,'Theo presses Start.','His PC gets the latest world and starts it.'],
  [17.4,28.6,'Now Theo’s hosting.',[[17.4,22.3,'Friends join his PC instead.'],[22.3,25.5,'Maya’s app shows Theo as the host.'],[25.5,28.6,'Same address, so everyone just rejoins.']]]];
 // Who is on screen, and when: [name, in, out]
 const scenes=[['Maya',-1,10.35],['Theo',10.15,22.45],['Maya',22.25,99]];
 const people={Maya:'#3dd68c',Theo:'#62a8ff'};
 function plateAt(who,t){
  if(who==='Theo')return t<13.3?'ready':t<13.78?'startHover':t<13.95?'startDown':t<15?'launch':t<17.2?'boot':'live';
  if(t>22)return 'after';
  return t<2.95?'host':t<3.38?'stopHover':t<3.55?'stopDown':t<5?'saving':t<6.3?'copy':t<8.2?'sending':'done';
 }
 // Highlight rings on the part of the app that changes, in window px.
 const rings=[[2.25,3.85,'Maya',[441,81,136,36]],[4.1,8.1,'Maya',[256,129,900,32]],[10.9,12.45,'Theo',[252,124,398,21]],[12.55,14.1,'Theo',[441,81,136,36]],[14.3,17.0,'Theo',[256,129,900,32]],[18.0,21.7,'Theo',[257,191,158,70]],[23.0,25.4,'Maya',[256,119,900,66]],[25.6,27.7,'Maya',[933,67,223,36]]];
 const cursors=[['Maya',1.05,1.25,2.9,3.38,3.55,3.75,4.35],['Theo',11.65,11.8,13.28,13.78,13.95,14.15,14.75]];
 const arrow=new Path2D('M0 0L4 34Q4.5 36 6 34L13 26L19 39Q20 41 22 40L26 38Q28 37 27 35L21 23L32 23Q35 23 32 20L2 -1Q0 -2 0 0Z');
 function type(s,x,y,size,weight,color,spacing=-.03){c.font=`${weight} ${size}px Manrope`;c.fillStyle=color;c.letterSpacing=size*spacing+'px';c.fillText(s,x,y);return c.measureText(s).width}
 function card(who,a,b){
  const inA=a<0?1:e(a,a+.55),outA=1-e(b-.45,b),alpha=Math.min(inA,outA);if(alpha<=0)return;
  // Rise in, lift out: vertical only, so the window never crosses the frame's right edge.
  const dy=(a<0?0:24*(1-inA))-18*(1-outA);const plate=plateAt(who,t);
  save(()=>{c.globalAlpha*=alpha;c.translate(L.x,L.card+dy);
   const edge=()=>{c.beginPath();c.roundRect(0,0,L.w,cardH,L.radius)};
   save(()=>{edge();c.shadowColor='#000a';c.shadowBlur=60*S;c.shadowOffsetY=18*S;c.fillStyle='#0b0d0c';c.fill()});
   save(()=>{edge();c.clip();
    save(()=>{c.scale(k,k);c.drawImage(plates[plate],0,0,CW,CH);
     const stopping=['saving','copy','sending'].includes(plate),booting=['launch','boot'].includes(plate);
     if(stopping||booting){const i=Math.max(0,Math.floor((t-(booting?13.95:3.55))*40))%30,sx=(booting?466:463)-X0;save(()=>{c.beginPath();c.arc(sx+10,99,9.2,0,7);c.clip();c.drawImage(spins[booting?'boot':'saving'][i],sx,89,20,20)})}
     for(const [ra,rb,rwho,[x,y,w,h]] of rings){if(rwho!==who||t<ra||t>rb)continue;const v=e(ra,ra+.35)*(1-e(rb-.35,rb)),g=5+5*(1-e(ra,ra+.35));
      save(()=>{c.globalAlpha*=v;c.beginPath();c.roundRect(x-X0-g,y-g,w+2*g,h+2*g,10);c.fillStyle='#4de09412';c.fill();c.shadowColor='#4de094aa';c.shadowBlur=16*S;c.lineWidth=2.2/k;c.strokeStyle=mint;c.stroke()})}
     for(const [cwho,show,go,arrive,press,click,leave,gone] of cursors){if(cwho!==who||t<show||t>gone)continue;
      const p=e(go,arrive),q=e(leave,gone),bx=509-X0,by=103;const x=mix(bx+260,bx,p)+90*q,y=mix(by+170,by,p)-36*Math.sin(Math.PI*p)+60*q,d=e(press-.04,press+.08)-e(click,click+.14);
      save(()=>{c.globalAlpha*=e(show,show+.3)*(1-q);c.translate(x,y);c.scale(1-.14*d,1-.14*d);c.fillStyle='#fafbfa';c.lineWidth=2.3;c.strokeStyle='#0b0f0e';c.shadowColor='#000b';c.shadowBlur=6*S;c.shadowOffsetY=3;c.stroke(arrow);c.fill(arrow)})}
    });
    const fade=c.createLinearGradient(0,cardH-cardH*.2,0,cardH);fade.addColorStop(0,'#0b0d0c00');fade.addColorStop(1,'#0b0d0c');c.fillStyle=fade;c.fillRect(0,cardH*.8,L.w,cardH*.2);
   });
   edge();c.lineWidth=1.3;c.strokeStyle='#d6ffea2e';c.stroke();
  });
 }
 function chip(who,a,b){
  const alpha=(a<0?1:e(a,a+.45))*(1-e(b-.3,b+.05));if(alpha<=0)return;
  save(()=>{c.globalAlpha*=alpha;const r=L.chipH/2,y=L.chip+6*(a<0?0:1-e(a,a+.45));
   c.beginPath();c.arc(L.x+r,y+r,r,0,7);c.fillStyle=people[who];c.fill();
   c.textAlign='center';type(who[0],L.x+r,y+r+L.chipFont*.36,L.chipFont,800,'#06140d',0);c.textAlign='left';
   type(who+'’s PC',L.x+L.chipH+L.chipH*.36,y+r+L.chipFont*.36,L.chipFont,700,light,-.01)});
 }
 function caption([a,b,title,sub]){
  const inT=a===0?1:e(a,a+.45),inS=a===0?1:e(a+.15,a+.6),out=1-e(b-.3,b);if(Math.min(inT,out)<=0)return;
  save(()=>{c.globalAlpha*=inT*out;type(title,L.x,L.title+10*(1-inT),L.titleSize,760,light)});
  const subs=Array.isArray(sub)?sub:[[a,b,sub]];
  for(const [sa,sb,line] of subs){const si=sa===0?1:e(sa+.15,sa+.6),so=1-e(sb-.3,sb);if(Math.min(si,so)<=0)continue;
   save(()=>{c.globalAlpha*=Math.min(inT,out)*si*so;type(line,L.x,L.sub+8*(1-si),L.subSize,550,L.subColor,-.01)})}
 }
 function progress(){const n=steps.length,w=(L.w-(n-1)*L.gap)/n;
  steps.forEach(([a,b],i)=>{const x=L.x+i*(w+L.gap);c.fillStyle='#ffffff1f';c.beginPath();c.roundRect(x,L.seg,w,L.segH,L.segH/2);c.fill();
   const f=clip((t-a)/(b-a));if(f>0){c.fillStyle=mint;c.beginPath();c.roundRect(x,L.seg,Math.max(L.segH,w*f),L.segH,L.segH/2);c.fill()}});
 }
 window.draw=t0=>{t=t0;c.setTransform(S,0,0,S,0,0);c.globalAlpha=1;c.fillStyle=bg;c.fillRect(0,0,W,H);
  c.globalAlpha=e(0,.6)*(1-e(28.2,28.9));
  if(c.globalAlpha>0){progress();for(const [who,a,b] of scenes){chip(who,a,b)}for(const cap of captions)caption(cap);for(const [who,a,b] of scenes)card(who,a,b)}
  c.globalAlpha=1;return cv.toDataURL('image/png').split(',')[1]};
 window.LEN=LEN;
}
