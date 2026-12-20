# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** 

A’ilah Nailul Fa’izah (103072400042)

Krisna Putra Wicaksana (103072400079)

Ulil Albab An-Nuha (103072430017)

## Factor I — Codebase

**Temuan:** Kredensial asli berupa password database dan API key sk_live_... tertulis langsung di kode, sehingga ikut ter-commit dan tersimpan permanen di riwayat git. Menghapusnya pada commit berikutnya tidak cukup karena nilainya tetap bisa dilihat di commit lama. Selain itu, prinsip Factor I menghendaki satu codebase yang dipakai untuk banyak deploy seperti dev, staging, dan produksi. Karena nilai konfigurasi tertanam di kode, setiap lingkungan baru memaksa developer mengedit kode, dan akhirnya muncul versi kode yang berbeda-beda untuk tiap lingkungan. Path /Users/developer-a/... juga menunjukkan bahwa kode ini ditulis dengan asumsi laptop satu orang developer saja.

**Perbaikan:**
- Password dan API key dihapus dari kode. Nilainya diisi dari luar kode lewat environment variable (lihat Factor III), sehingga satu kode yang sama bisa dipakai di semua lingkungan.
- Password dan API key lama dianggap sudah bocor, jadi harus diganti dengan yang baru.
- File rahasia dan file sementara (seperti `.env` dan `.venv`) dimasukkan ke `.gitignore` agar tidak ikut ter-commit.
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

**Perbaikan 3:** 
- Pesan tersebut diubah agar tidak lagi menampilkan username dan password.

### Mengapa Environment Variable Lebih Baik daripada Hardcoded?

Menyimpan konfigurasi di environment variable memisahkan **kode aplikasi** (yang sama di semua lingkungan) dari **konfigurasi deploy** (yang berbeda antara laptop developer, staging, dan produksi). Berikut alasan utamanya beserta skenario konkret kegagalan jika konfigurasi di-hardcode:

1. **Keamanan kredensial di repositori git**
   - *Skenario gagal:* Password database dan `PAYMENT_API_KEY` produksi yang di-hardcode ikut ter-commit dan ter-push ke repositori publik. Bot pemindai rahasia dapat langsung mengeksploitasi kredensial tersebut untuk mengakses database atau mengirim permintaan transaksi berbayar. Sekalipun barisnya dihapus di commit berikutnya, nilainya tetap tersimpan di riwayat git (`git log -S`).
   - *Dengan env var:* Kredensial tidak pernah masuk ke source code maupun riwayat git, cukup disuntikkan saat runtime di masing-masing server.
2. **Isolasi antar-lingkungan (`dev`, `staging`, `produksi`)**
   - *Skenario gagal:* URL payment gateway dan database produksi tertanam di kode. Saat developer menjalankan uji coba di lokal atau staging, aplikasi bisa tidak sengaja memukul endpoint produksi atau menulis data uji ke database pelanggan asli.
   - *Dengan env var:* Satu codebase yang identik dapat dijalankan di dev, staging, maupun produksi hanya dengan mengganti nilai `DATABASE_URL` dan `PAYMENT_API_URL`.
3. **Portabilitas lintas mesin dan container**
   - *Skenario gagal:* `LOG_PATH = "/Users/developer-a/foodgo/logs/app.log"` hanya ada di laptop satu developer. Saat dipindahkan ke mesin Windows anggota tim lain, server Linux, atau container Docker, aplikasi langsung crash dengan `FileNotFoundError`.
   - *Dengan env var:* Lokasi log dapat disesuaikan dengan sistem target lewat `LOG_PATH`, atau dibiarkan kosong agar log langsung keluar ke stdout (praktik standar di container/cloud).
4. **Kemudahan rotasi rahasia tanpa ubah kode**
   - *Skenario gagal:* Jika API key atau password database harus segera diganti karena insiden kebocoran, konfigurasi hardcoded memaksa tim mengedit kode, commit ulang, build ulang, lalu deploy ulang.
   - *Dengan env var:* Nilai variabel cukup diperbarui di konfigurasi lingkungan server/platform, lalu proses aplikasi di-restart tanpa mengubah kode sedikit pun.

## Ringkasan Perubahan di `fixed_app.py`

Dibandingkan dengan `bad_app.py`, berikut perubahan yang dilakukan:
1. **Menghapus seluruh kredensial dan konfigurasi hardcoded** (`DATABASE_URL`, `PAYMENT_API_KEY`, URL payment gateway, dan `LOG_PATH`) dari kode sumber.
2. **Membaca konfigurasi dari environment variable** melalui fungsi `load_config()` dengan validasi *fail-fast*: jika `DATABASE_URL`, `PAYMENT_API_KEY`, atau `PAYMENT_API_URL` belum diisi, aplikasi langsung berhenti dengan pesan error yang jelas dan merujuk ke `.env.example`.
3. **Menambahkan fungsi `format_safe_db_info()`** menggunakan `urllib.parse.urlparse` agar pesan startup hanya mencetak skema, host, port, dan nama database — tidak lagi membocorkan username maupun password ke stdout.
4. **Membuat logging portabel di `catat_log()`**: jika `LOG_PATH` diisi, direktori induk dibuat otomatis jika belum ada lalu log ditulis ke file; jika `LOG_PATH` kosong, log dicetak langsung ke stdout sehingga tidak bergantung pada path lokal tertentu.
5. **Menambahkan parameter `timeout=10`** pada pemanggilan `requests.post()` di `kirim_notifikasi_pembayaran()` dan membaca URL endpoint dari `PAYMENT_API_URL`.
6. **Menambahkan file pendukung** berupa `app/requirements.txt` (versi `requests` terkunci), `.env.example` (panduan variabel tanpa kredensial asli), `.gitignore` (mengabaikan `.env`, `.venv`, dan file cache/log lokal), serta bukti pengujian di `bukti/bukti-after.log`.
