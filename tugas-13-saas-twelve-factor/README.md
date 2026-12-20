# Tugas 13 (Pekan 13) — SaaS & Twelve-Factor App

**Materi terkait:** Software as a Service (SaaS), Twelve-Factor App Methodology.

## Studi Kasus

Aplikasi SaaS sering **rusak saat dipindahkan** dari laptop developer ke lingkungan produksi ("kerja di laptop saya, kok di server error?"). Penyebab paling umum: konfigurasi hardcoded, dependency tidak terkunci versinya, dan asumsi lingkungan lokal yang tidak berlaku di server.

## Ringkasan

Aplikasi contoh `bad_app.py` sengaja dibuat melanggar prinsip Twelve-Factor App. Kami mengaudit aplikasi tersebut pada tiga faktor (Codebase, Dependencies, Config), membuktikan pelanggarannya dengan menjalankan aplikasi, lalu memperbaikinya di `fixed_app.py`. File `bad_app.py` sengaja tidak diubah sebagai bukti "before".

## Hasil Audit

### Factor I — Codebase

- **Pelanggaran:** Password database dan API key tertulis di kode sehingga tersimpan permanen di riwayat git. Kode juga mengasumsikan satu laptop developer.
- **Perbaikan:** Kredensial dan path lokal dihapus dari kode (`fixed_app.py`) dan dipindahkan ke environment variable agar satu codebase dapat dipakai di semua lingkungan. File `.gitignore` ditambahkan untuk mengecualikan `.env` dan `.venv`, serta `.env.example` disediakan sebagai panduan variabel tanpa nilai rahasia. Kredensial lama yang sudah ter-commit dianggap bocor dan harus dirotasi.

### Factor II — Dependencies

- **Pelanggaran:** requests dipakai tetapi tidak dideklarasikan di file mana pun, dan tidak ada virtual environment. Program gagal dengan ModuleNotFoundError di lingkungan baru.
- **Perbaikan:** Dibuat `app/requirements.txt` yang mendeklarasikan dependency `requests` dengan versi terkunci, dan instalasi dilakukan di dalam virtual environment terpisah agar konsisten dan terisolasi dari package sistem.

### Factor III — Config

- **Pelanggaran:** Alamat database, API key, URL payment gateway, dan lokasi log tertulis langsung di kode. Program gagal dengan FileNotFoundError di mesin lain.
- **Perbaikan:** Seluruh konfigurasi (`DATABASE_URL`, `PAYMENT_API_KEY`, `PAYMENT_API_URL`, dan `LOG_PATH`) dibaca dari environment variable di `fixed_app.py`. Aplikasi menerapkan validasi *fail-fast* jika variabel wajib kosong, menggunakan stdout sebagai fallback bila `LOG_PATH` tidak diisi, dan menyembunyikan kredensial database pada output startup.

### Temuan tambahan

Saat dijalankan, `bad_app.py` mencetak alamat database lengkap dengan password ke layar, sehingga password bisa bocor lewat output aplikasi. Di versi perbaikan, password tidak lagi dicetak.

## Struktur Submission

```
tugas-13-saas-twelve-factor/
├── README.md          # Ringkasan hasil audit
├── AUDIT-TEMPLATE.md   # Isi dan simpan sebagai laporan audit
├── JURNAL.md
├── app/
│   ├── bad_app.py      # JANGAN diubah - bukti "before"
│   ├── fixed_app.py     # Versi perbaikan kalian
│   └── requirements.txt # Dependency dengan versi terkunci (bagian dari perbaikan)
└── bukti/
```

## Rubrik Penilaian (Tugas 13)

| Komponen | Bobot | Kriteria |
|---|---|---|
| Kelengkapan temuan audit | 30% | Semua pelanggaran utama di 3 faktor (Codebase, Dependencies, Config) ditemukan |
| Kualitas perbaikan (`fixed_app.py`) | 35% | Config lewat env var, dependency terkunci versi, tidak ada path hardcoded |
| Kejelasan laporan audit | 20% | Pemetaan pelanggaran → perbaikan jelas dan spesifik |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya ke AI daftar 12 faktor secara umum untuk orientasi; **tidak boleh** meminta AI menemukan pelanggaran di `bad_app.py` atau menuliskan isi `fixed_app.py` untuk kalian. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `AUDIT-TEMPLATE.md` wajib menjelaskan **kenapa** menyimpan config di environment variable lebih baik daripada hardcoded — termasuk skenario konkret yang bisa gagal jika prinsip ini dilanggar (mis. kredensial ter-commit ke repo publik — akan dibahas lebih dalam di Tugas 14).
