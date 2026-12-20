# Jurnal Proses — Tugas 13

## Proses audit
- **Pelanggaran yang ditemukan pertama kali:** Kredensial hardcoded (`DATABASE_URL` berisi password dan `PAYMENT_API_KEY` produksi), path lokal `/Users/developer-a/foodgo/logs/app.log`, serta pemakaian `import requests` tanpa file `requirements.txt`.
- **Pelanggaran yang baru ditemukan setelah diskusi ulang & pengujian (`bukti-before.log`):**
  - URL endpoint payment gateway (`https://api.paymentgateway.example.com/v1/notify`) di dalam `kirim_notifikasi_pembayaran` juga hardcoded sehingga tidak bisa dibedakan antara sandbox dan produksi.
  - Saat dijalankan setelah `requests` terpasang, `bad_app.py` mencetak `DATABASE_URL` lengkap beserta username dan password ke stdout sebelum akhirnya crash dengan `FileNotFoundError`.
  - Pengecekan `git log -S "SuperSecret123"` membuktikan bahwa kredensial yang terlanjur ter-commit tetap tersimpan permanen di riwayat git.

## Proses perbaikan
- **Kendala saat membuat `fixed_app.py`:**
  - Memastikan pesan startup tetap informatif (menampilkan target database) tanpa membocorkan kredensial; diselesaikan dengan mem-parsing `DATABASE_URL` memakai `urllib.parse.urlparse` sehingga hanya skema, host, port, dan nama database yang dicetak.
  - Menangani perbedaan kompatibilitas versi `requests` antar versi Python (mis. Python 3.14 vs Python 3.9) serta memastikan aplikasi tetap *fail-fast* dengan pesan error yang jelas saat environment variable wajib belum diset.
  - Memastikan logging tetap berjalan di berbagai OS/container tanpa path hardcoded dengan menjadikan `LOG_PATH` opsional (fallback ke stdout jika tidak diisi) dan membuat direktori induk otomatis jika `LOG_PATH` diisi.
- **Verifikasi:** Hasil uji skenario *fail-fast*, output aman tanpa password dengan log ke stdout, dan log ke file kustom dicatat di `bukti/bukti-after.log`.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
|---|---|---|---|---|
| 20 Desember 2026 | ChatGPT | Bantu susun kebutuhan dependency aplikasi Python agar dapat dijalankan secara konsisten di lingkungan berbeda | AI menyarankan penggunaan requirements.txt dan virtual environment | Menerapkan saran dengan mencantumkan package requests beserta versinya di requirements.txt |
| 20 Desember 2026 | ChatGPT | Jelaskan ringkas prinsip Factor I (Codebase), Factor II (Dependencies), dan Factor III (Config) pada Twelve-Factor App beserta praktik umumnya di Python | AI menjelaskan pemisahan kode dari konfigurasi lewat environment variable, penguncian versi di `requirements.txt`, serta penggunaan `.env.example` dan `.gitignore` | Memetakan konsep tersebut ke hasil audit`bad_app.py` di `AUDIT-TEMPLATE.md` dan menentukan daftar variabel yang perlu dipindahkan ke env var 
| 20 Desember 2026 | ChatGPT | Bagaimana pola umum di Python untuk membaca environment variable wajib agar fail-fast dan mem-parse URL database tanpa menampilkan password? | AI menyarankan pengecekan `os.getenv()` di awal program serta penggunaan`urllib.parse.urlparse` untuk mengambil host, port, dan nama database saja | Menulis sendiri fungsi `load_config()` dan`format_safe_db_info()` di `fixed_app.py`, menambahkan fallback log ke stdout jika `LOG_PATH` kosong, lalu mengujinya sendiri untuk`bukti-after.log` |

