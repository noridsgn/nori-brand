// the «ن» alone for the cover, then the cover itself
const {chromium}=require('/opt/npm-tools/node_modules/playwright');const fs=require('fs'),{spawn}=require('child_process');
(async()=>{const s=spawn('python3',['-m','http.server','8803'],{stdio:'ignore'});await new Promise(r=>setTimeout(r,800));
const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']});const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
await p.goto('http://localhost:8803/index.html');await p.waitForFunction(()=>window.ready);await p.evaluate(()=>window.ready);
fs.writeFileSync('cover_nun.png',Buffer.from((await p.evaluate(()=>renderNun())).split(',')[1],'base64'));
await p.goto('http://localhost:8803/cover.html');await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(400);await p.screenshot({path:'../cover.png'});await b.close();s.kill();})();
