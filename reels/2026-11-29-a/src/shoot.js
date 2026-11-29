// node shoot.js <html> id:out.png ...  -> screenshot of each element (used for the drawn photos and the cover)
const path=require('path');const {chromium}=require('playwright');
(async()=>{const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});
const p=await b.newPage({viewport:{width:2000,height:2000}});await p.goto('file://'+path.resolve(process.argv[2]));
await p.evaluate(()=>document.fonts.ready);await p.waitForTimeout(300);
for(const a of process.argv.slice(3)){const [id,out]=a.split(':');await (await p.$('#'+id)).screenshot({path:path.resolve(out)});}
await b.close();})();
