const puppeteer = require('puppeteer-core');
(async () => {
  const b = await puppeteer.launch({
    executablePath: 'C:/Program Files/Google/Chrome/Application/chrome.exe',
    headless: 'new',
    args: ['--no-sandbox', '--disable-dev-shm-usage'],
  });
  const p = await b.newPage();
  p.on('requestfailed', (r) => console.log('GAGAL-REQ', r.url(), r.failure() && r.failure().errorText));
  console.log('versi chrome:', await b.version());
  const t0 = Date.now();
  try {
    const resp = await p.goto('http://127.0.0.1:8000/barang', { waitUntil: 'domcontentloaded', timeout: 20000 });
    console.log('status:', resp && resp.status(), 'ms:', Date.now() - t0);
    console.log('judul:', await p.title());
    console.log('panjang html:', (await p.content()).length);
  } catch (e) {
    console.log('ERROR goto:', e.message, 'ms:', Date.now() - t0);
  }
  await b.close();
})();
