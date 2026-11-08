#!/usr/bin/env python3
"""Sisir calque dan frasa berbelit pada naskah Modul 06.

Setiap pasangan (lama, baru) dicocokkan dengan spasi/baris baru yang fleksibel,
tetapi tidak boleh melewati baris kosong (batas paragraf).
Jalankan dari folder kerja `modul pabw`:
    python _tools/sisir-bahasa-m6.py
"""
import re
import sys

BERKAS = r"_sumber_v2/Modul 06 - Membangun REST API dengan Laravel (SUMBER v2).md"

GANTI = [
    # judul dan rujukannya
    ("Bagian 1.4.1 memeriksa titik tolak proyek, bagian 1.4.2",
     "Bagian 1.4.1 memeriksa kondisi proyek di akhir Modul 5, bagian 1.4.2"),
    ("a. Titik tolak proyek", "a. Kondisi proyek di akhir Modul 5"),

    # catatan produksi dibuang, sisakan peringatan yang berguna
    ("Satu hal yang perlu diketahui sejak awal: seluruh tangkapan layar pada modul ini diambil setelah modul selesai dikerjakan. Karena itu beberapa gambar sudah memperlihatkan berkas dan rute yang baru ditambahkan modul ini, misalnya dua controller di folder Api dan kelas ApiResponse.",
     "Beberapa gambar pada modul ini memperlihatkan berkas dan rute yang baru ditambahkan, misalnya dua controller di folder Api dan kelas ApiResponse."),

    # 1.4.1
    ("Kebutuhan yang belum terpenuhi terletak di sisi program lain.",
     "Kebutuhan yang belum terpenuhi datang dari program lain."),
    ("Mereka membutuhkan jalur data terpisah yang menjawab JSON.",
     "Aplikasi semacam itu membutuhkan jalur data tersendiri yang menjawab JSON."),
    ("Modul ini menyelesaikan jalur tersebut.",
     "Modul ini melengkapi jalur tersebut."),
    ("Seluruh migrasi lama masih berstatus berjalan sehingga tidak ada pekerjaan",
     "Seluruh migrasi lama sudah dijalankan (berstatus Ran) sehingga tidak ada pekerjaan"),
    ("Sebelum berkas baru dibuat, tidak ada yang perlu dicadangkan.",
     "Tidak ada berkas lama yang perlu dicadangkan sebelum mulai."),

    # 1.4.2
    ("Pemanggil tidak perlu mengetahui isi internal pemanggil yang lain, cukup bentuk permintaan dan bentuk jawabannya.",
     "Pihak yang memanggil tidak perlu mengetahui isi internal pihak yang dipanggil, cukup bentuk permintaan dan bentuk jawabannya."),
    ("sehingga keduanya dapat berkembang sendiri-sendiri.",
     "sehingga keduanya dapat dikembangkan secara terpisah."),
    ("Kode itu tidak muncul pada contoh materi umum, tetapi tepat secara semantik: permintaan sah, namun bertentangan dengan keadaan data saat itu.",
     "Kode itu jarang dipakai pada contoh sederhana, tetapi tepat secara semantik: permintaannya sah, hanya bertentangan dengan keadaan data saat itu."),
    ("Dokumen itu memuat tiga tipe data JSON, yaitu string pada kode_barang, number pada stok dan harga, serta tidak ada nilai boolean maupun null karena kedua tipe itu tidak diperlukan tabel barang.",
     "Dokumen itu memakai dua tipe data JSON, yaitu string pada kode_barang dan number pada stok serta harga. Tipe boolean dan null tidak dipakai karena tidak ada kolom yang memerlukannya."),

    # 1.4.3
    ("g. Penamaan, versi, dan batas penyarangan",
     "g. Penamaan, versi, dan sumber daya bersarang"),
    ("Ketiga, penyarangan sumber daya dibatasi satu tingkat.",
     "Ketiga, sumber daya bersarang dibatasi satu tingkat."),

    # 1.4.4
    ("a. Kedudukan controller pada API", "a. Peran controller pada API"),
    ("pengecualian yang berujung pada kode 404.",
     "pengecualian yang menghasilkan kode 404."),
    ("setiap kategori membawa jumlah barang yang memakainya",
     "setiap kategori memuat jumlah barang yang memakainya"),
    ("server hanya menerima data jadi.",
     "server hanya menerima data yang sudah tersusun."),
    ("Yang perlu dipegang, controller tidak boleh memuat kueri basis data yang rumit. Kueri tersebut tempatnya di model.",
     "Yang perlu diingat, controller tidak boleh memuat kueri basis data yang rumit. Kueri seperti itu tempatnya di model."),

    # 1.4.5
    ("Klien API menulis satu potong kode untuk membaca jawaban.",
     "Klien API menulis satu bagian kode untuk membaca jawaban."),
    ("dan kesalahan baca terjadi justru pada kondisi gagal ketika informasi paling",
     "dan kesalahan pembacaan terjadi justru pada kondisi gagal ketika informasi paling"),
    ("agar body tidak membawa bagian kosong yang tidak dipakai.",
     "agar body tidak memuat bagian kosong yang tidak dipakai."),
    ("Validasi yang gagal dan data yang tidak ditemukan dilempar sebagai pengecualian oleh Laravel. Bila dibiarkan, pengecualian itu dijawab dengan halaman HTML yang",
     "Laravel melempar validasi yang gagal dan data yang tidak ditemukan sebagai pengecualian. Bila dibiarkan, pengecualian itu dijawab dengan halaman HTML yang"),
    ("Bagian yang perlu diperhatikan, kode 404 di sini berasal dari route model binding,",
     "Yang perlu diperhatikan, kode 404 di sini berasal dari route model binding,"),
    ("Materi umum menyatakan bahwa permintaan tanpa header `Accept: application/json` akan dijawab dengan pengalihan 302. Klaim itu diuji ulang pada proyek ini, dan hasilnya berbeda untuk rute API.",
     "Banyak panduan menyatakan bahwa permintaan tanpa header `Accept: application/json` akan dijawab dengan pengalihan 302. Pernyataan itu diuji pada proyek ini, dan hasilnya berbeda untuk rute API."),

    # 1.4.6
    ("Peramban hanya mengirim GET ketika alamat diketik pada address bar.",
     "Peramban hanya mengirim GET ketika alamat diketik pada kolom alamat."),
    ("tetapi pada proyek ini kebijakan JSON untuk `api/*` sudah menjamin bentuk jawaban.",
     "tetapi pada proyek ini kebijakan JSON untuk `api/*` sudah menjamin bentuk jawabannya."),

    # 1.4.7
    ("b. Fase baca: daftar dengan pencarian dan pagination",
     "b. Tahap baca: daftar dengan pencarian dan pagination"),
    ("c. Fase baca: satu data", "c. Tahap baca: satu data"),
    ("d. Fase tambah data", "d. Tahap tambah data"),
    ("e. Fase ubah data", "e. Tahap ubah data"),
    ("f. Fase hapus data", "f. Tahap hapus data"),
    ("Konsekuensinya, method show hanya berisi satu baris pengembalian response.",
     "Konsekuensinya, method show hanya berisi satu baris yang mengembalikan response."),
    ("pesan yang muncul menyebut kategori tidak ada di basis data, bukan pesan galat basis data.",
     "pesan yang muncul menyebut kategori tidak ada, bukan pesan galat dari basis data."),
    ("Perilaku DELETE pada modul ini idempotent dalam arti keadaan akhirnya sama,",
     "Perilaku DELETE pada modul ini bersifat idempotent dalam arti keadaan akhirnya sama,"),
    ("Poin keenam belum sepenuhnya ditutup oleh modul ini.",
     "Poin keenam belum sepenuhnya diselesaikan modul ini."),
    ("sehingga siapa pun yang dapat menjangkau server dapat mengubah data.",
     "sehingga siapa pun yang dapat mengakses server dapat mengubah data."),

    # 1.6
    ("sehingga siapa pun yang dapat menjangkau server dapat membaca bahkan mengubah data.",
     "sehingga siapa pun yang dapat mengakses server dapat membaca bahkan mengubah data."),
    ("Akibatnya pada klien perlu dinyatakan jelas.",
     "Akibat pada klien perlu dinyatakan dengan jelas."),
    ("Harga yang dibayar adalah satu pemeriksaan tambahan pada method store sebelum data disimpan.",
     "Konsekuensinya, method store perlu satu pemeriksaan tambahan sebelum data disimpan."),
]


def pola(teks: str) -> re.Pattern:
    bagian = [re.escape(k) for k in teks.split(" ")]
    return re.compile(r"[ \n]+".join(bagian))


def main() -> int:
    with open(BERKAS, encoding="utf-8") as f:
        isi = f.read()

    gagal = []
    for lama, baru in GANTI:
        p = pola(lama)
        temuan = p.findall(isi)
        jumlah = len(temuan)
        if jumlah == 0:
            gagal.append(lama[:70])
            continue
        if "```" in lama or "\n\n" in lama:
            print("!! pola mengandung pagar atau paragraf:", lama[:50])
        isi = p.sub(lambda m: baru, isi, count=1)
        print(f"ok ({jumlah}) {lama[:60]}...")

    with open(BERKAS, "w", encoding="utf-8") as f:
        f.write(isi)

    if gagal:
        print("\nTIDAK DITEMUKAN:")
        for g in gagal:
            print("  -", g)
        return 1
    print("\nseluruh penggantian diterapkan:", len(GANTI))
    return 0


if __name__ == "__main__":
    sys.exit(main())
