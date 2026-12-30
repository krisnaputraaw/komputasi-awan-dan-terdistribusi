# Tugas 12 (Pekan 12) — Implementasi PaaS

**Materi terkait:** Platform as a Service (PaaS).

## Studi Kasus

Pengembang FoodGo ingin fokus menulis **kode aplikasi Python** tanpa mau mengurus sistem operasi server, *patching* keamanan, atau konfigurasi web server — inilah nilai jual utama PaaS dibanding IaaS (Tugas 11).

## Catatan Biaya (Baca Sebelum Mulai)

Berbeda dari tugas lain di repo ini, tugas ini **memang perlu mendaftar akun** di penyedia PaaS — tapi tetap **gratis, tanpa tagihan**, selama kalian pakai tingkatan *free tier* dan tidak memasukkan data kartu pembayaran ke fitur berbayar. Rekomendasi platform yang **tidak meminta kartu kredit sama sekali** untuk tier gratis:

- **[Render](https://render.com/)** — free tier "Web Service", cukup daftar pakai akun GitHub, tidak perlu kartu kredit.
- **[PythonAnywhere](https://www.pythonanywhere.com/)** — free tier "Beginner", tidak perlu kartu kredit.

Jika kelompok kalian ingin coba platform lain (Railway, Fly.io, dll.) yang mungkin meminta verifikasi kartu, itu **pilihan opsional dan risiko kalian sendiri** — pastikan paham batas *free tier*-nya dan set budget alert, jangan sampai tertagih. Dosen **tidak mewajibkan** platform yang meminta kartu kredit.

## Tugas Kelompok

1. Gunakan skeleton aplikasi web sederhana di `app/app.py` (Flask) — lengkapi TODO agar aplikasi menampilkan info dasar (mis. nama kelompok, waktu server, dan endpoint `/health`).
2. **Uji lokal dulu** sebelum deploy:
   ```bash
   cd app
   python3 -m venv venv && source venv/bin/activate
   pip install -r requirements.txt
   python3 app.py
   # buka http://localhost:5000
   ```
3. Deploy ke platform PaaS pilihan kalian (ikuti tutorial resmi platform tsb — umumnya: hubungkan repo GitHub kalian, platform otomatis build & jalankan tanpa kalian mengatur OS/web server).
4. Catat **link aplikasi yang aktif** (URL publik) di `README.md`.
5. Tulis analisis: apa saja yang **tidak perlu kalian urus sendiri** dibanding jika ini dideploy manual sebagai IaaS di Tugas 11 (mis. OS patching, instalasi web server, konfigurasi port, TLS/HTTPS otomatis).

## Analisis yang Wajib Ditulis di `README.md`

1. Link aplikasi yang aktif + screenshot aplikasi diakses dari browser.
2. Tabel perbandingan **tanggung jawab kalian vs tanggung jawab platform** (kaitkan ke *Shared Responsibility* yang akan dibahas lebih dalam di Tugas 14).
3. Apa yang terjadi jika aplikasi kalian butuh **library sistem operasi khusus** yang tidak didukung platform PaaS (mis. driver khusus) — jelaskan kapan justru IaaS/kontainer custom (Tugas 11) lebih tepat dibanding PaaS.

## Hasil Implementasi & Analisis (Kelompok 7)

### 1. Link Aplikasi Aktif & Bukti Pengujian

- **URL Publik (Halaman Utama):** https://ailahfaizah.pythonanywhere.com
- **URL Endpoint Health Check:** https://ailahfaizah.pythonanywhere.com/health
- **Platform PaaS:** PythonAnywhere (Free Tier *Beginner*, tanpa kartu kredit)
- **Aplikasi:** Flask (`app/app.py`) dengan dependensi terkunci di `app/requirements.txt` (`flask==3.0.3`, `gunicorn==22.0.0`). Endpoint `/` menampilkan identitas `Kelompok 7` beserta waktu server, sedangkan `/health` mengembalikan respons JSON `{"status": "ok", "timestamp": "..."}`.

#### Screenshot Aplikasi Live (Browser)

![Tampilan aplikasi live di browser](bukti/06-browser.png)

*Akses langsung ke `https://ailahfaizah.pythonanywhere.com` melalui HTTPS menampilkan respons `Kelompok 7 - Waktu server: 2026-12-30 10:20:16.284204`.*

#### Screenshot Dashboard Platform PaaS (PythonAnywhere)

![Dashboard Web App PythonAnywhere](bukti/07-dashboard.png)

*Dashboard konfigurasi web app `ailahfaizah.pythonanywhere.com` pada PythonAnywhere yang menampilkan kontrol Reload, status masa aktif (*Best before date*: 30 Januari 2027), dan statistik trafik.*

#### Ringkasan Bukti Proses di Folder `bukti/`

| File Bukti | Deskripsi |
|---|---|
| [`bukti/01-install.txt`](bukti/01-install.txt) | Log instalasi dependensi lokal (`flask==3.0.3`, `gunicorn==22.0.0`, `Werkzeug-3.1.9`, `Jinja2-3.1.6`, dll.) |
| [`bukti/02-server-lokal.txt`](bukti/02-server-lokal.txt) | Log server Flask berjalan lokal pada `http://127.0.0.1:5000` dengan respons `200 OK` untuk `GET /` dan `GET /health` |
| [`bukti/03-uji-lokal.txt`](bukti/03-uji-lokal.txt) | Output respons HTTP lokal (`GET /` teks dan `GET /health` JSON) sebelum deployment |
| [`bukti/04-build-deploy.txt`](bukti/04-build-deploy.txt) | Log instalasi dependensi di server PythonAnywhere serta log startup & reload **uWSGI 2.0.28** dengan virtualenv `/home/ailahfaizah/.virtualenvs/tugas12` |
| [`bukti/05-uji-publik.txt`](bukti/05-uji-publik.txt) | Output pengujian HTTP ke URL publik (`Server: PythonAnywhere`) untuk `GET /` dan `GET /health` yang keduanya mengembalikan `200 OK` |
| [`bukti/06-browser.png`](bukti/06-browser.png) | Screenshot akses aplikasi live melalui browser dengan HTTPS |
| [`bukti/07-dashboard.png`](bukti/07-dashboard.png) | Screenshot dashboard konfigurasi Web App di PythonAnywhere |

### 2. Perbandingan Tanggung Jawab: Pengguna vs Platform PaaS (*Shared Responsibility*)

Jika dibandingkan dengan **Tugas 11 (IaaS)** — di mana kami harus menyiapkan image OS Ubuntu 22.04 dari awal, menulis `Dockerfile` dan `provision.sh`, menginstal paket sistem (`curl`, `python3`), serta mengelola jalannya service secara mandiri — pada **Tugas 12 (PaaS dengan PythonAnywhere)** sebagian besar lapisan infrastruktur dan runtime sudah ditangani otomatis oleh platform:

| Lapisan / Aspek | Tanggung Jawab Pengguna (Kelompok 7) | Tanggung Jawab Platform (PythonAnywhere) | Perbedaan Nyata dibanding IaaS (Tugas 11) |
|---|---|---|---|
| **Kode Aplikasi & Endpoint** | Menulis kode Flask (`app/app.py`), menentukan route `/` dan `/health`, serta menangani format output. | Tidak ikut campur dalam logika bisnis aplikasi. | Sama-sama dikelola pengguna, tetapi di PaaS fokus utama hanya pada lapisan ini. |
| **Dependensi Aplikasi** | Mendeklarasikan library di `app/requirements.txt`, membuat virtualenv `tugas12`, dan menjalankan `pip install`. | Menyediakan lingkungan isolasi virtualenv dan cache wheel (`/usr/share/pip-wheels`). | Di Tugas 11 harus menginstal paket OS & runtime Python terlebih dahulu lewat `apt` di `Dockerfile`/`provision.sh`. |
| **Konfigurasi Aplikasi (WSGI)** | Menunjuk direktori source code, path virtualenv (`/home/ailahfaizah/.virtualenvs/tugas12`), dan entry point WSGI di dashboard, lalu klik *Reload*. | Menyediakan template file WSGI dan mekanisme *Emperor* uWSGI untuk me-reload worker secara aman. | Tidak perlu menulis script startup service atau mengelola daemon secara manual. |
| **Web Server & Process Manager** | Tidak perlu menginstal atau mengonfigurasi server web. | Menyediakan dan menjalankan **uWSGI 2.0.28**, worker process, UNIX socket (`/var/sockets/ailahfaizah.pythonanywhere.com/socket`), serta reverse proxy (`Server: PythonAnywhere`). | Di IaaS, pengguna harus menginstal serta mengonfigurasi Nginx/Apache dan Gunicorn/systemd sendiri. |
| **Jaringan, Port, & TLS/HTTPS** | Langsung menggunakan domain publik `https://ailahfaizah.pythonanywhere.com`. | Mengatur DNS subdomain, routing trafik HTTP/HTTPS, firewall, serta sertifikat TLS/HTTPS otomatis. | Tidak perlu membuka port manual, mengatur IP publik, atau memasang sertifikat Let's Encrypt sendiri. |
| **Sistem Operasi, Patching, & Hardware** | Tidak memiliki akses root dan tidak perlu mengurus OS. | Mengelola host AWS Linux (`Linux-6.8.0-1069-aws`, Ubuntu 22.04), pembaruan keamanan (*OS patching*), kapasitas CPU/RAM, dan penyimpanan fisik. | Di Tugas 11 (IaaS), pembaruan OS dan konfigurasi lingkungan sistem sepenuhnya menjadi tanggung jawab pengguna. |

Dalam model ***Shared Responsibility***, PaaS memindahkan tanggung jawab operasional dari lapisan infrastruktur hingga runtime/web server ke penyedia layanan (*security **of** the cloud*), sementara pengguna tetap bertanggung jawab atas keamanan kode, dependensi aplikasi, kredensial/konfigurasi, dan data aplikasi (*security **in** the cloud*).

### 3. Keterbatasan PaaS terhadap Library OS Khusus & Kapan IaaS/Kontainer Custom Lebih Tepat

Karena pengguna pada platform PaaS seperti PythonAnywhere beroperasi di lingkungan *sandbox* tanpa hak akses `root`/`sudo`, beberapa hal berikut akan terjadi jika aplikasi membutuhkan **library sistem operasi khusus** (misalnya driver perangkat keras/GPU, modul kernel Linux tertentu, atau paket native `apt` yang tidak tersedia di sistem bawaan platform):

1. **Instalasi gagal atau ditolak:** Perintah tingkat sistem seperti `apt-get install`, kompilasi modul kernel, atau pemasangan driver kustom tidak dapat dijalankan karena keterbatasan izin (*privilege*) di lingkungan PaaS.
2. **Ketergantungan pada lingkungan yang ditetapkan penyedia:** Versi OS (Ubuntu 22.04), versi Python yang tersedia, serta konfigurasi web server (uWSGI) ditentukan oleh penyedia PaaS sehingga tidak bisa dimodifikasi secara bebas.
3. **Keterbatasan proses latar belakang dan arsitektur:** Paket gratis PaaS umumnya membatasi koneksi keluar, jumlah worker, durasi proses, serta tidak mendukung service daemon kustom di luar pola web WSGI/ASGI.

**Kapan IaaS atau Kontainer Custom (seperti Tugas 11) lebih tepat dibanding PaaS:**
- Aplikasi membutuhkan **library OS/C/C++ spesifik**, *custom binary*, atau **driver khusus** (misalnya driver GPU CUDA, perangkat IoT, atau library pemrosesan media/PDF versi tertentu yang tidak disediakan PaaS).
- Aplikasi memerlukan **kontrol penuh atas sistem operasi, kernel, firewall, jaringan privat (VPC), atau web server** (misalnya tuning khusus Nginx, WebSocket skala besar, atau protokol non-HTTP).
- Tim membutuhkan **portabilitas penuh lintas cloud** menggunakan *container image* (`Dockerfile`) agar lingkungan lokal dan produksi identik hingga level OS, serta menghindari *vendor lock-in* pada satu penyedia PaaS.

Sebaliknya, untuk aplikasi web standar seperti layanan Flask FoodGo yang hanya bergantung pada paket Python umum, **PaaS jauh lebih efisien** karena mempercepat deployment dan menghilangkan beban pemeliharaan server.

## Struktur Submission

```
tugas-12-implementasi-paas/
├── README.md      # Link aplikasi aktif + analisis
├── JURNAL.md       # Kendala saat deploy (error build, dsb)
├── app/
│   ├── app.py
│   └── requirements.txt
└── bukti/          # Screenshot aplikasi live + dashboard platform PaaS
```

## Rubrik Penilaian (Tugas 12)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Aplikasi berhasil di-deploy & aktif | 40% | Link diakses dosen/asisten dan benar-benar berfungsi saat penilaian |
| Analisis tanggung jawab PaaS vs IaaS | 30% | Perbandingan konkret, bukan definisi umum |
| Bukti proses deploy | 15% | Screenshot dashboard platform, log build |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI langkah umum deploy ke platform PaaS untuk orientasi awal; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py` atau menuliskan analisis akhir tanggung jawab PaaS vs IaaS. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- Karena hasil akhirnya adalah link publik yang bisa dicek langsung, dosen/asisten akan mengakses aplikasi kalian **secara langsung saat penilaian** — pastikan tetap aktif (tidak di-sleep karena tidak dipakai lama, atau kalian tahu cara membangunkannya) sampai jadwal penilaian selesai.
- `JURNAL.md` wajib mencatat langkah konfigurasi apa saja yang dilakukan di dashboard platform (bukan cuma "klik deploy") beserta screenshot tiap langkah penting di `bukti/`.
