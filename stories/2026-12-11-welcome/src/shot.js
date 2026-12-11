const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
for(const s of [1,2,3]){const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));p.on('console',m=>console.log(m.text()));
await p.goto('file://'+__dirname+'/story.html?s='+s);await p.evaluate(()=>run());
const d=await p.evaluate(()=>document.getElementById('gl').toDataURL('image/png'));require('fs').writeFileSync(__dirname+`/../story-0${s}.png`,Buffer.from(d.split(',')[1],'base64'));await p.close();}
await b.close();})();
