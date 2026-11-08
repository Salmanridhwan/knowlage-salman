/**
 * tangkap-403-m5.cjs — tangkapan layar halaman 403 (staf membuka area admin).
 *
 *   NODE_PATH=C:/Salman/PROJEK/JagoAISchool/node_modules \
 *     node _tools/tangkap-403-m5.cjs "<folder-keluaran>"
 */
const puppeteer = require('puppeteer-core');
const path = require('path');

const BASE = 'http://127.0.0.1:8000';
const OUT = process.argv[2] || path.join(__dirname, '..', '_gambar', '_mentah_m5');
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars'],
    defaultViewport: { width: 1280, height: 900 },
  });
  const page = await browser.newPage();

  await page.goto(BASE + '/login', { waitUntil: 'networkidle2' });
  await page.type('input[name="email"]', 'staf@inventaris.test', { delay: 12 });
  await page.type('input[name="password"]', 'staf12345', { delay: 12 });
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle2' }).catch(() => {}),
    page.evaluate(() => {
      const t = [...document.querySelectorAll('button')].find((b) =>
        b.textContent.trim().toLowerCase().includes('masuk'));
      (t || document.querySelector('button[type="submit"]')).click();
    }),
  ]);
  console.log('login staf ->', page.url());

  const resp = await page.goto(BASE + '/barang/sampah', { waitUntil: 'networkidle2' });
  console.log('status /barang/sampah =', resp.status(), '| URL =', page.url());
  await page.screenshot({ path: path.join(OUT, 'M5_11_staf_403.png'), fullPage: true });

  // Dashboard staf: pastikan menu Sampah tidak dirender
  await page.goto(BASE + '/dashboard', { waitUntil: 'networkidle2' });
  const adaMenuSampah = await page.evaluate(() =>
    !!document.querySelector('a[href$="/barang/sampah"]'));
  console.log('menu Sampah tampil untuk staf?', adaMenuSampah);
  await page.screenshot({ path: path.join(OUT, 'M5_12_dashboard_staf.png'), fullPage: true });

  await browser.close();
  console.log('selesai');
})().catch((e) => { console.error('GAGAL:', e.message); process.exit(1); });
