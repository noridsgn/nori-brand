// node render.js page.html out.mp4 dur fps
const {chromium}=require('playwright');const {spawn}=require('child_process');
(async()=>{const [,,page,out,dur,fps='30']=process.argv;const N=Math.round(+dur*+fps);
 const b=await chromium.launch({executablePath:'/usr/bin/google-chrome'});const p=await b.newPage({viewport:{width:1080,height:1920}});
 await p.goto('file://'+require('path').resolve(page));await p.waitForFunction('window.ready===true');await p.evaluate('document.fonts.ready');
 if(!(await p.evaluate("document.fonts.check('700 40px Plex')")))throw 'font';
 const ff=spawn('ffmpeg',['-loglevel','error','-y','-f','image2pipe','-framerate',fps,'-c:v','mjpeg','-i','-','-c:v','libx264','-preset','veryfast','-crf','18','-pix_fmt','yuv420p','-r',fps,out]);
 for(let i=0;i<N;i++){await p.evaluate(t=>frame(t),i/+fps);const buf=await p.screenshot({type:'jpeg',quality:92});if(!ff.stdin.write(buf))await new Promise(r=>ff.stdin.once('drain',r));if(i%300==0)console.log(i,'/',N)}
 ff.stdin.end();await new Promise(r=>ff.on('close',r));await b.close();console.log('done',out)})();
