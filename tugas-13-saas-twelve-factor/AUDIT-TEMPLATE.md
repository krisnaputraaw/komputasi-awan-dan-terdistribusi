# Laporan Audit Twelve-Factor App — `bad_app.py`

**Kelompok:** [nama kelompok]

## Factor I — Codebase

**Temuan:** Kredensial asli berupa password database dan API key sk_live_... tertulis langsung di kode, sehingga ikut ter-commit dan tersimpan permanen di riwayat git. Menghapusnya pada commit berikutnya tidak cukup karena nilainya tetap bisa dilihat di commit lama. Selain itu, prinsip Factor I menghendaki satu codebase yang dipakai untuk banyak deploy seperti dev, staging, dan produksi. Karena nilai konfigurasi tertanam di kode, setiap lingkungan baru memaksa developer mengedit kode, dan akhirnya muncul versi kode yang berbeda-beda untuk tiap lingkungan. Path /Users/developer-a/... juga menunjukkan bahwa kode ini ditulis dengan asumsi laptop satu orang developer saja.

**Perbaikan:** [...]

## Factor II — Dependencies

**Temuan:** Baris import requests memakai package pihak ketiga, tetapi tidak ada satu pun file yang mendeklarasikannya, termasuk requirements.txt yang memang tidak ada. Aplikasi hanya berasumsi bahwa requests sudah terpasang di sistem, sehingga di server atau laptop lain yang belum memilikinya program langsung gagal dengan ModuleNotFoundError. Tanpa versi yang dikunci, tiap orang juga bisa memakai versi requests yang berbeda dan perilakunya bisa berbeda antar-lingkungan. Selain itu belum ada isolasi dependency karena tidak ada virtual environment.

**Perbaikan:** [tunjukkan isi `requirements.txt` yang kalian buat, dengan versi terkunci]

## Factor III — Config

**Temuan 1:** Ada tiga nilai konfigurasi yang tertulis langsung di kode. Pertama, DATABASE_URL memuat username, password, dan host database sekaligus. Kedua, PAYMENT_API_KEY memuat API key produksi. Ketiga, URL https://api.paymentgateway.example.com/v1/notify di dalam fungsi kirim_notifikasi_pembayaran juga hardcoded, padahal lingkungan dev atau staging biasanya memakai endpoint sandbox yang berbeda dari produksi.
**Perbaikan 1:** [bagaimana caranya lewat environment variable]

**Temuan 2:** LOG_PATH = "/Users/developer-a/foodgo/logs/app.log" adalah path lokal milik satu developer. Di server atau container folder tersebut tidak ada, sehingga open(LOG_PATH, "a") akan error.
**Perbaikan 2:** [...]

## Ringkasan Perubahan di `fixed_app.py`

[Daftar singkat semua perubahan dibanding `bad_app.py`]
