/**
 * tangkap-ui-modul4.cjs - tangkapan layar NYATA untuk naskah Modul 4 PABW.
 *
 * Menjalankan seluruh alur Modul 4 pada aplikasi yang benar-benar hidup
 * (php artisan serve di 127.0.0.1:8000), lalu menyimpan tangkapan tiap tahap
 * ke folder keluaran. Dialog confirm() tombol Hapus diterima otomatis.
 *
 * Catatan: tangkapan "validasi gagal" dikirim lewat form.submit() supaya
 * validasi HTML5 di sisi peramban dilewati (tanpa itu, peramban menahan
 * pengiriman dan pesan galat dari server tidak pernah tampil).
 *
 * Selektor mengikuti tampilan Bootstrap 5:
 *   - ringkasan galat validasi  -> .alert-danger  (komponen galat-validasi)
 *   - tombol aksi baris         -> td.aksi a / td.aksi form button
 *   - tombol Pulihkan di sampah -> td.pe-3 form button (tanpa kelas .aksi)
 *
 * Jalankan (folder kerja `modul pabw`):
 *   NODE_PATH=C:/Salman/PROJEK/JagoAISchool/node_modules \
 *     node _tools/tangkap-ui-modul4.cjs "<folder-keluaran>"
 */
const puppeteer = require('puppeteer-core');
const fs = require('fs');
const path = require('path');

const BASE = 'http://127.0.0.1:8000';
const OUT = process.argv[2] || path.join(__dirname, '..', '_gambar', '_mentah_m4');
const CHROME = 'C:/Program Files/Google/Chrome/Application/chrome.exe';

const KODE = 'BRG-020';
const NAMA_AWAL = 'Penghapus Papan Tulis';
const NAMA_UBAH = 'Penghapus Papan Tulis Besar';

fs.mkdirSync(OUT, { recursive: true });

const tidur = (ms) => new Promise((r) => setTimeout(r, ms));

async function buka(page, url, penanda = 'body') {
  await page.goto(url, { waitUntil: 'domcontentloaded', timeout: 60000 });
  await page.waitForSelector(penanda, { timeout: 60000 });
  await tidur(250);
}

async function kirim(page, selektorTombol = 'button[type=submit]') {
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'domcontentloaded', timeout: 60000 }),
    page.click(selektorTombol),
  ]);
  await page.waitForSelector('body', { timeout: 60000 });
  await tidur(250);
}

async function isi(page, selektor, nilai) {
  // Kosongkan nilai bawaan (value="0") sebelum mengetik supaya tidak jadi "0140".
  await page.waitForSelector(selektor);
  await page.$eval(selektor, (el) => { el.value = ''; });
  if (nilai !== '') await page.type(selektor, nilai);
}

/** Pasang nilai langsung (dipakai untuk isian yang sengaja tidak sah). */
async function paksa(page, selektor, nilai) {
  await page.$eval(selektor, (el, v) => { el.value = v; }, nilai);
}

async function isiForm(page, data) {
  await isi(page, '#kode_barang', data.kode);
  await isi(page, '#nama_barang', data.nama);
  await page.select('#id_kategori', data.kategori);
  await isi(page, '#stok', data.stok);
  await isi(page, '#satuan', data.satuan);
  await isi(page, '#harga', data.harga);
}

(async () => {
  const browser = await puppeteer.launch({
    executablePath: CHROME,
    headless: 'new',
    args: ['--no-sandbox', '--hide-scrollbars'],
  });
  const page = await browser.newPage();
  await page.setViewport({ width: 980, height: 640, deviceScaleFactor: 2 });
  page.on('dialog', async (d) => { await d.accept(); });

  const catat = [];
  async function bidik(nama) {
    await tidur(350);
    await page.screenshot({ path: path.join(OUT, nama), fullPage: true });
    // Rekam teks halaman pada saat tangkapan diambil -> bukti isi tanpa perlu mata.
    const teks = await page.evaluate(() => document.body.innerText.replace(/\n{2,}/g, '\n').trim());
    catat.push({ nama, url: page.url(), judul: await page.title(), teks: teks.slice(0, 1500) });
    console.log('OK', nama, '<-', page.url());
  }

  console.log('-- 1. validasi gagal (dikirim tanpa validasi HTML5)');
  await buka(page, `${BASE}/barang/create`, '#kode_barang');
  await paksa(page, '#kode_barang', 'ab');
  await paksa(page, '#nama_barang', 'ab');
  await paksa(page, '#id_kategori', '99');
  await paksa(page, '#stok', '-5');
  await paksa(page, '#satuan', '');
  await paksa(page, '#harga', '-1');
  await Promise.all([
    page.waitForNavigation({ waitUntil: 'domcontentloaded', timeout: 60000 }),
    page.evaluate(() => document.querySelector('form').submit()),
  ]);
  await page.waitForSelector('.alert-danger', { timeout: 30000 });
  await bidik('m4_01_validasi_gagal.png');

  console.log('-- 2. simpan data sah');
  await buka(page, `${BASE}/barang/create`, '#kode_barang');
  await isiForm(page, { kode: KODE, nama: NAMA_AWAL, kategori: '1', stok: '30', satuan: 'pcs', harga: '7500' });
  await kirim(page);
  await bidik('m4_02_flash_tambah.png');

  await buka(page, `${BASE}/barang?q=Penghapus`, 'table tbody');
  await bidik('m4_03_baris_baru.png');

  console.log('-- 3. form ubah terisi nilai sekarang');
  const tautanUbah = await page.$eval('table tbody tr td.aksi a[href$="/edit"]', (a) => a.href);
  await buka(page, tautanUbah, '#nama_barang');
  await bidik('m4_04_form_ubah.png');

  console.log('-- 4. simpan perubahan');
  await isiForm(page, { kode: KODE, nama: NAMA_UBAH, kategori: '1', stok: '35', satuan: 'pcs', harga: '8000' });
  await kirim(page);
  await bidik('m4_05_flash_ubah.png');

  await buka(page, `${BASE}/barang?q=Penghapus`, 'table tbody');
  await bidik('m4_06_data_berubah.png');

  console.log('-- 5. hapus (soft delete)');
  await kirim(page, 'td.aksi form button[type=submit]');
  await bidik('m4_07_flash_hapus.png');

  await buka(page, `${BASE}/barang?q=Penghapus`, 'table tbody');
  await bidik('m4_08_daftar_bersih.png');

  console.log('-- 6. halaman sampah');
  await buka(page, `${BASE}/barang/sampah`, 'table tbody');
  await bidik('m4_09_sampah.png');

  console.log('-- 7. pulihkan');
  await kirim(page, 'td form button.btn-success');
  await bidik('m4_10_flash_pulihkan.png');

  console.log('-- 8. detail relasi');
  await buka(page, `${BASE}/barang/1`, 'table tbody');
  await bidik('m4_11_detail_relasi.png');

  console.log('-- 9. kategori dengan jumlah barang');
  await buka(page, `${BASE}/kategori`, 'table tbody');
  await bidik('m4_12_kategori_relasi.png');

  fs.writeFileSync(path.join(OUT, 'catatan.json'), JSON.stringify(catat, null, 2));
  await browser.close();
  console.log('\nselesai:', catat.length, 'tangkapan di', OUT);
})().catch((e) => { console.error('GAGAL:', e.message); process.exit(1); });
