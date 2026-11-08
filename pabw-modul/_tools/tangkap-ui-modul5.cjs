/**
 * tangkap-ui-modul5.cjs — tangkapan layar NYATA untuk naskah Modul 5 PABW.
 *
 * Menjalankan alur autentikasi pada aplikasi yang benar-benar hidup
 * (php artisan serve di 127.0.0.1:8000) memakai Chrome headless:
 *   register -> dashboard -> halaman terproteksi -> 403 staf -> logout.
 *
 * Jalankan (folder kerja `modul pabw`):
 *   NODE_PATH=C:/Salman/PROJEK/JagoAISchool/node_modules \
 *     node _tools/tangkap-ui-modul5.cjs "<folder-keluaran>"
 */
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const BASE = 'http://127.0.0.1:8000';
const OUT = process.argv[2] || path.join(__dirname, '..', '_gambar', '_mentah_m5');
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

const ADMIN = { email: 'admin@inventaris.test', sandi: 'admin12345' };
const STAF = { email: 'staf@inventaris.test', sandi: 'staf12345' };

fs.mkdirSync(OUT, { recursive: true });

const jeda = (ms) => new Promise((r) => setTimeout(r, ms));

async function simpan(page, nama) {
  const berkas = path.join(OUT, nama + '.png');
  await page.screenshot({ path: berkas, fullPage: true });
  const ukuran = fs.statSync(berkas).size;
  console.log('  tersimpan', nama + '.png', ukuran + ' B');
}

async function isiDanKirim(page, isian, tombolTeks) {
  for (const [nama, nilai] of Object.entries(isian)) {
    const el = await page.$(`input[name="${nama}"]`);
    if (!el) throw new Error('input tidak ditemukan: ' + nama);
    await el.click({ clickCount: 3 });
    await el.type(nilai, { delay: 12 });
  }
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle2' }).catch(() => {}),
    page.evaluate((teks) => {
      const tombol = [...document.querySelectorAll('button')]
        .find((b) => b.textContent.trim().toLowerCase().includes(teks));
      if (tombol) tombol.click();
      else document.querySelector('form').submit();
    }, tombolTeks),
  ]);
  await jeda(400);
}

async function logout(page) {
  await page.goto(BASE + '/dashboard', { waitUntil: 'networkidle2' });
  const form = await page.$('form[action$="/logout"]');
  if (!form) {
    console.log('  (form logout tidak ada — halaman publik)');
    return;
  }
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'networkidle2' }).catch(() => {}),
    form.evaluate((f) => f.submit()),
  ]);
  await jeda(400);
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--disable-gpu', '--hide-scrollbars', '--window-size=1280,900'],
    defaultViewport: { width: 1280, height: 900 },
  });

  const page = await browser.newPage();

  // 1. Halaman registrasi (tampilan Breeze + teks Indonesia)
  await page.goto(BASE + '/register', { waitUntil: 'networkidle2' });
  await simpan(page, 'M5_01_register');

  // 2. Registrasi pengguna baru -> langsung masuk dashboard
  const emailBaru = `petugas${Date.now().toString().slice(-6)}@inventaris.test`;
  await isiDanKirim(page, {
    name: 'Sari Petugas Baru',
    email: emailBaru,
    password: 'rahasia12345',
    password_confirmation: 'rahasia12345',
  }, 'daftar');
  await jeda(600);
  console.log('  setelah registrasi, URL =', page.url());
  await simpan(page, 'M5_02_dashboard_setelah_register');

  // 3. Keluar, lalu tampilkan halaman login
  await logout(page);
  await page.goto(BASE + '/login', { waitUntil: 'networkidle2' });
  console.log('  halaman login, URL =', page.url());
  await simpan(page, 'M5_03_login');

  // 4. Akses halaman terproteksi tanpa login -> dialihkan ke login
  await page.goto(BASE + '/barang', { waitUntil: 'networkidle2' });
  console.log('  /barang tanpa login, URL akhir =', page.url());
  await simpan(page, 'M5_04_redirect_ke_login');

  // 5. Login sebagai admin -> intended() kembali ke /barang
  await page.goto(BASE + '/barang', { waitUntil: 'networkidle2' });
  await isiDanKirim(page, { email: ADMIN.email, password: ADMIN.sandi }, 'masuk');
  await jeda(600);
  console.log('  setelah login dari /barang, URL =', page.url());
  await simpan(page, 'M5_05_intended_kembali_ke_barang');

  // 6. Dashboard admin
  await page.goto(BASE + '/dashboard', { waitUntil: 'networkidle2' });
  await simpan(page, 'M5_06_dashboard_admin');

  // 7. Halaman khusus admin
  await page.goto(BASE + '/barang/sampah', { waitUntil: 'networkidle2' });
  await simpan(page, 'M5_07_sampah_admin_200');

  // 8. Logout dari dashboard (form POST) -> kembali ke halaman publik
  await logout(page);
  console.log('  setelah logout, URL =', page.url());
  await simpan(page, 'M5_08_setelah_logout');

  // 9. Tombol Back setelah logout -> halaman dashboard tidak boleh terbuka
  await page.goBack({ waitUntil: 'networkidle2' }).catch(() => {});
  await jeda(500);
  console.log('  setelah tombol Back, URL =', page.url());
  await simpan(page, 'M5_09_setelah_tombol_back');

  // 10. Login gagal berulang -> pesan pembatasan percobaan (rate limiter)
  for (let i = 1; i <= 6; i++) {
    await page.goto(BASE + '/login', { waitUntil: 'networkidle2' });
    await isiDanKirim(page, { email: ADMIN.email, password: 'salah-terus' }, 'masuk');
    console.log('    percobaan gagal ke-' + i);
  }
  await simpan(page, 'M5_10_batas_percobaan_login');

  // 11. Login sebagai staf -> halaman admin ditolak 403
  await page.goto(BASE + '/login', { waitUntil: 'networkidle2' });
  await isiDanKirim(page, { email: STAF.email, password: STAF.sandi }, 'masuk');
  await jeda(600);
  await page.goto(BASE + '/barang/sampah', { waitUntil: 'networkidle2' });
  await simpan(page, 'M5_11_staf_403');

  // 12. Dashboard staf (tanpa area admin)
  await page.goto(BASE + '/dashboard', { waitUntil: 'networkidle2' });
  await simpan(page, 'M5_12_dashboard_staf');

  await browser.close();
  console.log('\nSELESAI. Keluaran di', OUT);
})().catch((e) => {
  console.error('GAGAL:', e.message);
  process.exit(1);
});
