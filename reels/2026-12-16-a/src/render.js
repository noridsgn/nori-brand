const { chromium } = require('/opt/npm-tools/node_modules/playwright');
const fs = require('fs');
const { spawn } = require('child_process');
const times = process.argv[2] ? process.argv[2].split(',').map(Number) : null;
const FPS = 30, DUR = 38.6, SUB = times ? 1 : 3;
(async () => {
  const srv = spawn('python3', ['-m', 'http.server', String(process.env.PORT||8765)], { cwd: __dirname, stdio: 'ignore' });
  await new Promise(r => setTimeout(r, 800));
  const browser = await chromium.launch({ executablePath: '/usr/bin/google-chrome', args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
  const page = await browser.newPage({ viewport: { width: 1080, height: 1920 } });
  page.on('pageerror', e => console.log('err:', e.message));
  page.on('console', m => { if (m.type() === 'error') console.log('console:', m.text()); });
  await page.goto('http://localhost:'+(process.env.PORT||8765)+'/index.html');
  await page.waitForFunction(() => window.ready);
  await page.evaluate(() => window.ready);
  const out = times ? 'stills' : 'frames';
  fs.mkdirSync(out, { recursive: true });
  const list = times || Array.from({ length: Math.round(FPS * DUR) }, (_, i) => i / FPS);
  const start = process.argv[3] ? +process.argv[3] : 0, end = process.argv[4] ? +process.argv[4] : list.length;
  for (let i = start; i < end; i++) {
    const data = await page.evaluate(([t, s]) => { renderFrame(t, s); return document.getElementById('out').toDataURL('image/jpeg', .95); }, [list[i], SUB]);
    fs.writeFileSync(`${out}/${times ? 't' + list[i] : String(i).padStart(4, '0')}.jpg`, Buffer.from(data.split(',')[1], 'base64'));
  }
  await browser.close(); srv.kill();
})();
