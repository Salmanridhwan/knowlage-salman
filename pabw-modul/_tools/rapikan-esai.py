from docx import Document

DOCX = r"C:\Salman\KULIAH\ASPRAK\modul pabw\Modul 02 - Memulai dengan Laravel (PRAKTIKAN).docx"

BARU = {
    "a.": ("a. Laravel disebut framework opinionated karena keputusan besar sudah ditetapkan oleh kerangka "
           "kerjanya, bukan diserahkan kepada penulis kode: struktur direktori app/, routes/, dan resources/, "
           "cara mendefinisikan rute, ORM Eloquent, penamaan berkas migrasi, sampai konvensi nama tabel. Dua "
           "keuntungannya bagi proyek Sistem Inventaris Barang sampai modul akhir: pertama, pekerjaan berulang "
           "menjadi otomatis karena model dan controller cukup dibangkitkan satu perintah Artisan, sehingga "
           "waktu praktikan tersisa untuk logika seperti aturan stok minimum dan relasi barang ke kategori; "
           "kedua, pertahanan keamanan dasar ikut terbawa, sebab Eloquent memakai prepared statement PDO dan "
           "Blade meng-escape keluaran secara bawaan. Dua risikonya juga nyata: kurva belajar konvensi - salah "
           "menamai tabel (barangs ketika tabel sebenarnya barang) membuat data tidak tampil tanpa pesan "
           "kesalahan yang jelas - dan ketergantungan pada ekosistem, sebab proyek terikat Laravel 13/PHP 8.3 "
           "beserta pustaka pihak ketiga seperti Sanctum, sehingga setiap pemutakhiran versi menuntut "
           "pengujian ulang."),
    "b.": ("b. Kerja sama PSR-4 dan Composer menjelaskan mengapa kelas seperti "
           "App\\Http\\Controllers\\BarangController dapat dipanggil tanpa require. PSR-4 menetapkan pemetaan "
           "namespace ke folder: pada composer.json proyek ini namespace App\\ dipetakan ke direktori app/, "
           "sehingga kelas itu beralamat app/Http/Controllers/BarangController.php. Composer membaca pemetaan "
           "tersebut, menuliskannya ke vendor/composer/autoload_psr4.php, dan mendaftarkan autoloader sekali "
           "saja melalui require vendor/autoload.php di public/index.php. Sejak itu, satu baris use "
           "App\\Http\\Controllers\\BarangController; sudah cukup. Konsekuensinya, identitas kelas ditentukan "
           "namespace dan bukan letak berkas: memindahkan berkas tanpa menyesuaikan namespace membuat "
           "autoloader gagal menemukannya dan muncul Class not found."),
    "c.": ("c. Dari sisi keamanan, Laravel memindahkan tiga pertahanan yang di Modul 1 dikerjakan manual. SQL "
           "Injection: di Modul 1 query disiapkan dengan mysqli_prepare lalu diikat dengan bind_param, "
           "sedangkan di Laravel Eloquent dan query builder selalu memakai prepared statement. XSS: di Modul 1 "
           "keluaran wajib dibungkus htmlspecialchars() pada setiap echo, sedangkan di Laravel tanda {{ }} "
           "otomatis meng-escape keluaran. CSRF: Modul 1 belum memilikinya sehingga form rentan dikirim dari "
           "situs lain, sementara Laravel memasang middleware VerifyCsrfToken pada grup web, jadi setiap "
           "POST/PUT/DELETE wajib memuat token dari @csrf. Rute grup api berbeda karena stateless tanpa cookie "
           "sesi, sehingga tidak perlu CSRF dan digantikan autentikasi token Sanctum. Kesimpulannya, Laravel "
           "mengambil alih pekerjaan berulang dan pertahanan dasar, tetapi tanggung jawab akhir tetap pada "
           "penulis kode: memilih kolom yang ditampilkan, menghindari keluaran mentah, serta menjaga .env dan "
           "kunci aplikasi tetap rahasia."),
}

doc = Document(DOCX)
ps = doc.paragraphs
# buang paragraf label (a) yang berlebihan
for p in ps:
    if p.text.strip() == "a. Laravel sebagai framework opinionated, keuntungan, dan risikonya.":
        p._p.getparent().remove(p._p)

kunci = {"a.": "Laravel disebut framework opinionated",
         "b.": ("b. Kerja sama PSR-4", "Kerja sama PSR-4"),
         "c.": ("c. Dari sisi keamanan", "Dari sisi keamanan")}
for p in doc.paragraphs:
    t = p.text.strip()
    for tag, awal in kunci.items():
        cocok = awal if isinstance(awal, tuple) else (awal,)
        if any(t.startswith(x) for x in cocok):
            p.runs[0].text = BARU[tag]
            for r in p.runs[1:]:
                r.text = ""
            print(f"   esai {tag}: {len(BARU[tag].split())} kata")

doc.save(DOCX)
esai = [p.text for p in Document(DOCX).paragraphs
        if p.text.strip().startswith(("a. Laravel disebut", "b. Kerja sama PSR-4", "c. Dari sisi keamanan"))]
print("total esai:", sum(len(x.split()) for x in esai), "kata |", len(esai), "paragraf (soal minta 300-400)")
