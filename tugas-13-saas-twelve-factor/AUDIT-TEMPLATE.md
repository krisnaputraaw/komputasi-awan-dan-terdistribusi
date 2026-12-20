# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** Kredensial asli berupa password database dan API key sk_live_... tertulis langsung di kode, sehingga ikut ter-commit dan tersimpan permanen di riwayat git. Menghapusnya pada commit berikutnya tidak cukup karena nilainya tetap bisa dilihat di commit lama. Selain itu, prinsip Factor I menghendaki satu codebase yang dipakai untuk banyak deploy seperti dev, staging, dan produksi. Karena nilai konfigurasi tertanam di kode, setiap lingkungan baru memaksa developer mengedit kode, dan akhirnya muncul versi kode yang berbeda-beda untuk tiap lingkungan. Path /Users/developer-a/... juga menunjukkan bahwa kode ini ditulis dengan asumsi laptop satu orang developer saja.

**Perbaikan:**
- Password dan API key dihapus dari kode. Nilainya diisi dari luar kode lewat environment variable (lihat Factor III), sehingga satu kode yang sama bisa dipakai di semua lingkungan.
- Password dan API key lama dianggap sudah bocor, jadi harus diganti dengan yang baru.
- File rahasia dan file sementara (seperti .env dan .ven`) dimasukkan ke .gitignore agar tidak ikut ter-commit.
- Dibuat file .env.example berisi contoh palsu sebagai panduan variabel yang harus diisi.


## Factor II — Dependencies

**Temuan:** Baris import requests memakai package pihak ketiga, tetapi tidak ada satu pun file yang mendeklarasikannya, termasuk requirements.txt yang memang tidak ada. Aplikasi hanya berasumsi bahwa requests sudah terpasang di sistem, sehingga di server atau laptop lain yang belum memilikinya program langsung gagal dengan ModuleNotFoundError. Tanpa versi yang dikunci, tiap orang juga bisa memakai versi requests yang berbeda dan perilakunya bisa berbeda antar-lingkungan. Selain itu belum ada isolasi dependency karena tidak ada virtual environment.

**Perbaikan:**
- Dibuat file requirements.txt yang mencantumkan package beserta versinya, sehingga semua orang memakai versi yang sama.
- Package dipasang di virtual environment terpisah, jadi tidak bercampur dengan package sistem.


## Factor III — Config

**Temuan 1:** Ada tiga nilai konfigurasi yang tertulis langsung di kode. Pertama, DATABASE_URL memuat username, password, dan host database sekaligus. Kedua, PAYMENT_API_KEY memuat API key produksi. Ketiga, URL https://api.paymentgateway.example.com/v1/notify di dalam fungsi kirim_notifikasi_pembayaran juga hardcoded, padahal lingkungan dev atau staging biasanya memakai endpoint sandbox yang berbeda dari produksi.
**Perbaikan 1:** 
- Ketiga nilai dipindahkan ke environment variable, yaitu pengaturan yang diisi dari luar kode saat aplikasi dijalankan:
| Variabel | Isi |
|---|---|
| DATABASE_URL | Alamat database |
| PAYMENT_API_KEY | API key payment gateway |
| PAYMENT_API_URL | Alamat payment gateway (sandbox atau produksi) |

Jika ada yang belum diisi, aplikasi langsung berhenti dengan pesan error yang jelas. Untuk berpindah dari dev ke produksi, cukup mengganti isi variabel tanpa mengubah kode.

**Temuan 2:** LOG_PATH = "/Users/developer-a/foodgo/logs/app.log" adalah path lokal milik satu developer. Di server atau container folder tersebut tidak ada, sehingga open(LOG_PATH, "a") akan error.
**Perbaikan 2:** 
- Lokasi log diatur lewat variabel LOG_PATH. Jika tidak diisi, log ditampilkan langsung di layar, sehingga tidak butuh folder tertentu.

**Temuan 3:** Saat dijalankan, bad_app.py mencetak alamat database lengkap beserta password ke layar, sehingga password bisa bocor lewat output aplikasi.

**Perbaikan 2:** 
- Pesan tersebut diubah agar tidak lagi menampilkan username dan password.

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
