// «قالب العرض ينب بعض»: a 1920×1080 layered PSD (+ PNG). Each design box is a clip base, so a pasted design takes its shape with Ctrl+Alt+G.
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const {writePsdBuffer,readPsd}=require('ag-psd');const fs=require('fs');const {PNG}=require('pngjs');
const F=`<style>@font-face{font-family:Plex;font-weight:700;src:url(../../src/fonts/IBMPlexSansArabic-Bold.ttf)}@font-face{font-family:Plex;font-weight:500;src:url(../../src/fonts/IBMPlexSansArabic-Regular.ttf)}*{margin:0;box-sizing:border-box}body{width:1920px;height:1080px;font-family:Plex;direction:rtl;overflow:hidden;color:#0C0C0E}div{position:absolute}</style>`;
const box=(x,c,t)=>`<div style="left:${x}px;top:132px;width:600px;height:800px;background:${c};border-radius:6px"></div>`;
const L={
 bg:['الخلفية',`<div style="inset:0;background:#ECE9E3"></div>`],
 oldBox:['مكان القديم',box(990,'#CFCBC3')],newBox:['مكان اليديد',box(330,'#CFCBC3')],
 oldHint:['تلميح القديم (امسحه)',`<div style="left:990px;top:480px;width:600px;text-align:center;font-weight:500;font-size:30px;line-height:1.6;color:#6d6a63">الصق التصميم القديم<br>فوق هالطبقة</div>`],
 newHint:['تلميح اليديد (امسحه)',`<div style="left:330px;top:480px;width:600px;text-align:center;font-weight:500;font-size:30px;line-height:1.6;color:#6d6a63">الصق التصميم اليديد<br>فوق هالطبقة</div>`],
 oldT:['كلمة القديم',`<div style="left:990px;top:952px;width:600px;text-align:center;font-weight:700;font-size:40px;color:#77736b">القديم</div>`],
 newT:['كلمة اليديد',`<div style="left:330px;top:952px;width:600px;text-align:center;font-weight:700;font-size:40px">اليديد</div>`],
 line:['سطر النقطة اللي انحلّت (بدّله)',`<div style="right:330px;top:44px;width:1260px;font-weight:700;font-size:38px">النقطة اللي انحلّت: البراند صار مبيّن</div>`]};
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1920,height:1080}});const R={};
 for(const k in L){fs.writeFileSync('_t.html','<!DOCTYPE html><meta charset=utf-8>'+F+L[k][1]);await p.goto('file://'+process.cwd()+'/_t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(150);const g=PNG.sync.read(await p.screenshot({omitBackground:true}));R[k]=g;}
 const ins={oldBox:'../../src/img/v0.jpg',newBox:'../../src/img/v2.jpg'};
 const html=(ex)=>F+['bg','oldBox','newBox',...(ex?[]:['oldHint','newHint']),'oldT','newT','line'].map(k=>L[k][1]).join('')+(ex?`<img src="${ins.oldBox}" style="position:absolute;left:990px;top:132px;width:600px;height:800px;border-radius:6px"><img src="${ins.newBox}" style="position:absolute;left:330px;top:132px;width:600px;height:800px;border-radius:6px">`:'');
 for(const[n,e]of[['template-empty',0],['template-example',1]]){fs.writeFileSync('_t.html','<!DOCTYPE html><meta charset=utf-8>'+html(e));await p.goto('file://'+process.cwd()+'/_t.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(200);await p.screenshot({path:n+'.png'});}
 fs.unlinkSync('_t.html');
 const lay=(k,o={})=>{const g=R[k];let x0=1920,y0=1080,x1=0,y1=0;for(let y=0;y<1080;y++)for(let x=0;x<1920;x++)if(g.data[(y*1920+x)*4+3]){x0=Math.min(x0,x);y0=Math.min(y0,y);x1=Math.max(x1,x+1);y1=Math.max(y1,y+1);}
  const w=x1-x0,h=y1-y0,d=new Uint8ClampedArray(w*h*4);for(let y=0;y<h;y++)d.set(g.data.subarray(((y+y0)*1920+x0)*4,((y+y0)*1920+x1)*4),y*w*4);return{name:L[k][0],left:x0,top:y0,imageData:{width:w,height:h,data:d},...o};};
 const comp=PNG.sync.read(fs.readFileSync('template-empty.png'));
 const psd={width:1920,height:1080,imageData:{width:1920,height:1080,data:new Uint8ClampedArray(comp.data)},children:[lay('bg'),{name:'القديم',opened:true,children:[lay('oldBox'),lay('oldHint',{clipping:true}),lay('oldT')]},{name:'اليديد',opened:true,children:[lay('newBox'),lay('newHint',{clipping:true}),lay('newT')]},lay('line')]};
 fs.writeFileSync('قالب-القديم-واليديد.psd',writePsdBuffer(psd,{generateThumbnail:false}));
 const back=readPsd(fs.readFileSync('قالب-القديم-واليديد.psd'),{skipLayerImageData:true,skipCompositeImageData:true,skipThumbnail:true});console.log(back.width,back.height,JSON.stringify(back.children.map(c=>c.children?[c.name,c.children.map(x=>x.name+(x.clipping?'*':''))]:c.name)));
 await b.close();})();
