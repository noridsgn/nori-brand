const { chromium } = require('/opt/npm-tools/node_modules/playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome',args:['--use-angle=swiftshader','--enable-unsafe-swiftshader','--allow-file-access-from-files']});
const p=await b.newPage({viewport:{width:1080,height:1920}});p.on('pageerror',e=>console.log(e.message));
await p.goto('file://'+__dirname+'/cover4.html?img=04.jpg');await p.evaluate(()=>run());
const d=await p.evaluate(()=>document.getElementById('gl').toDataURL('image/png'));require('fs').writeFileSync(__dirname+'/c4.png',Buffer.from(d.split(',')[1],'base64'));await b.close();})();
