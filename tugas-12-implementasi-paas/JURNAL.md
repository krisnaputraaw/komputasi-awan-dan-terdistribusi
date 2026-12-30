# Jurnal Proses — Tugas 12

## Platform PaaS dipilih
- **Nama platform:** PythonAnywhere (Free Tier *Beginner*).
- **Alasan:** Tidak memerlukan kartu kredit untuk akun gratis (sesuai rekomendasi tugas), mendukung langsung aplikasi web Python/Flask dengan WSGI, menyediakan *Bash console* dan isolasi *virtual environment*, serta sudah menyertakan subdomain publik dan sertifikat HTTPS secara otomatis.

## Langkah Konfigurasi & Deployment

1. **Pengembangan & Uji Lokal**
   - Melengkapi `app/app.py` untuk menampilkan identitas `Kelompok 7` dan waktu server pada endpoint `/`, serta respons JSON status dan timestamp pada endpoint `/health`.
   - Menginstal dependensi dari `app/requirements.txt` (`flask==3.0.3` dan `gunicorn==22.0.0`) ke dalam *virtual environment* lokal (`bukti/01-install.txt`).
   - Menjalankan aplikasi secara lokal di port `5000` (`bukti/02-server-lokal.txt`) dan memverifikasi bahwa `GET /` dan `GET /health` mengembalikan status `200 OK` (`bukti/03-uji-lokal.txt`).

2. **Konfigurasi di Dashboard PythonAnywhere**
   - Membuat web app baru pada menu **Web** dengan domain `ailahfaizah.pythonanywhere.com` menggunakan runtime Python 3.13 (berjalan di atas Ubuntu 22.04 dengan server uWSGI 2.0.28).
   - Membuka **Bash Console** di PythonAnywhere, menyiapkan kode aplikasi di direktori home (`/home/ailahfaizah`), membuat *virtual environment* bernama `tugas12` di `/home/ailahfaizah/.virtualenvs/tugas12`, lalu menjalankan `pip install -r requirements.txt` hingga seluruh paket (`flask==3.0.3`, `gunicorn==22.0.0`, `Werkzeug`, `Jinja2`, dll.) terpasang (`bukti/04-build-deploy.txt`).
   - Pada tab **Web** di dashboard PythonAnywhere:
     - Mengatur *Source code* pada bagian **Code** ke folder aplikasi (*Working directory* tetap `/home/ailahfaizah/`).
     - Mengedit **WSGI configuration file** agar mengarahkan `sys.path` ke folder aplikasi dan mengimpor objek Flask `app` sebagai `application`.
     - Mengisi path **Virtualenv** dengan `/home/ailahfaizah/.virtualenvs/tugas12`.
   - Menekan tombol hijau **Reload ailahfaizah.pythonanywhere.com** pada dashboard (`bukti/07-dashboard.png`) agar uWSGI memuat ulang aplikasi menggunakan virtualenv `tugas12`. Log server pada `bukti/04-build-deploy.txt` memastikan `PEP 405 virtualenv detected: /home/ailahfaizah/.virtualenvs/tugas12` dan `WSGI app 0 (mountpoint='') ready in 1 seconds`.

3. **Verifikasi Publik**
   - Menguji endpoint publik `/` dan `/health` dari luar server (`bukti/05-uji-publik.txt`); keduanya mengembalikan `HTTP/1.1 200 OK` melalui `Server: PythonAnywhere`.
   - Membuka `https://ailahfaizah.pythonanywhere.com` langsung di browser untuk memastikan HTTPS aktif dan halaman tampil sesuai harapan (`bukti/06-browser.png`).

![Konfigurasi Code dan Virtualenv](bukti/08-code-virtualenv.png)

![Isi file WSGI](bukti/09-wsgi.png)

## Kendala saat deploy
- **Virtual environment belum terdeteksi saat startup awal uWSGI:** Pada log `bukti/04-build-deploy.txt` pukul `10:18:33`, uWSGI pertama kali berjalan menggunakan interpreter bawaan tanpa *virtual environment* proyek. **Solusi:** Mengisikan path `/home/ailahfaizah/.virtualenvs/tugas12` pada kolom *Virtualenv* di tab **Web** lalu menekan tombol **Reload**, sehingga pada startup pukul `10:20:12` uWSGI mendeteksi virtualenv `tugas12` dan aplikasi aktif tanpa error.
- **Perbedaan server aplikasi lokal vs produksi PaaS:** Secara lokal aplikasi dijalankan langsung dengan development server Werkzeug (`python3 app.py`) dan `requirements.txt` menyertakan `gunicorn`, sedangkan PythonAnywhere menjalankan aplikasi Flask lewat **uWSGI** melalui file konfigurasi WSGI. **Solusi:** Mengonfigurasi file WSGI PythonAnywhere untuk langsung mengimpor objek `app` dari `app.py` tanpa perlu menjalankan `gunicorn` atau `app.run()` secara manual.
- **Perbedaan lingkungan lokal dan server (versi Python & zona waktu):** Pengujian lokal dilakukan di Windows dengan Python 3.14.0 (zona waktu WIB), sementara server PythonAnywhere berjalan di Linux Ubuntu 22.04 dengan Python 3.13.1 (zona waktu UTC). **Solusi:** Menggunakan versi dependensi yang terkunci di `requirements.txt` agar kompatibel lintas lingkungan; waktu server yang tampil pada URL publik mengikuti zona waktu UTC server (`10:20` / `10:22 UTC`).
- **Batas masa aktif akun gratis (*Best before date*):** Pada free tier PythonAnywhere, web app akan otomatis dinonaktifkan setelah 1 bulan jika tidak diperpanjang (terlihat pada `bukti/07-dashboard.png`: aktif hingga *Saturday 30 January 2027*). **Solusi:** Memastikan tombol **Run until 1 month from today** di dashboard diperbarui secara berkala agar aplikasi tetap aktif selama periode penilaian.



## Link aplikasi aktif
- Halaman utama: https://ailahfaizah.pythonanywhere.com
- Health check: https://ailahfaizah.pythonanywhere.com/health

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 30 Desember 2026 | ChatGPT | Menyiapkan deployment aplikasi Flask ke PythonAnywhere menggunakan virtual environment dan konfigurasi WSGI | Memberikan arahan mengenai instalasi dependensi pada server, pengaturan virtual environment, konfigurasi WSGI, dan proses reload aplikasi | Mengikuti tahapan deployment melalui dashboard PythonAnywhere, menggunakan virtual environment tugas12, menyesuaikan konfigurasi aplikasi, kemudian melakukan reload web app |
| ... | ... | ... | ... | ... |
