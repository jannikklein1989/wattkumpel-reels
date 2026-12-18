// usage: node render.js <html> <outdir> stills t1,t2 | full <dur>
const puppeteer = require('puppeteer-core'); const fs = require('fs');
(async () => {
  const [html, out, mode, arg] = process.argv.slice(2);
  const b = await puppeteer.launch({ executablePath: '/usr/bin/google-chrome', headless: 'new', args: ['--no-sandbox','--allow-file-access-from-files'] });
  const p = await b.newPage(); await p.setViewport({ width: 1080, height: 1920 });
  await p.goto('file://' + html, { waitUntil: 'networkidle0' }); await p.evaluate(() => document.fonts.ready);
  fs.mkdirSync(out + '/frames', { recursive: true });
  if (mode === 'stills') { for (const t of arg.split(',').map(Number)) { await p.evaluate(t => window.__seek(t), t); await p.screenshot({ path: `${out}/still_${t}.jpg`, type: 'jpeg', quality: 88 }); } }
  else { const n = Math.round(Number(arg) * 30); for (let i = 0; i < n; i++) { await p.evaluate(t => window.__seek(t), i / 30); await p.screenshot({ path: `${out}/frames/${String(i).padStart(5,'0')}.jpg`, type: 'jpeg', quality: 92 }); } }
  await b.close();
})();
