# Tugas 10 (Pekan 10) — Arsitektur Cloud yang Skalabel

**Materi terkait:** Workload Distribution, Resource Pooling, Dynamic/Horizontal/Vertical Scalability, Load Balancing.

## Studi Kasus

Situs web tiket konser "TicketGo" **mogok total** karena tidak mampu menangani lonjakan **1 juta pengguna dalam 1 menit** saat penjualan tiket dibuka (fenomena *thundering herd*). Server tunggal mereka kehabisan koneksi dan CPU 100% dalam hitungan detik.

## Tugas Kelompok

Simulasikan (di laptop, memakai Docker Compose) sebuah arsitektur dengan **Load Balancer** di depan **beberapa instance aplikasi identik**, lalu buktikan dengan load test sederhana bahwa distribusi beban benar-benar terjadi.

### Yang Sudah Disediakan

- `app/app.py` — skeleton server HTTP super sederhana yang mengembalikan ID instance-nya sendiri (supaya kalian bisa melihat request mana ditangani instance mana).
- `nginx/nginx.conf` — skeleton konfigurasi Nginx sebagai Load Balancer, dengan 3 backend (`app1`, `app2`, `app3`).
- `docker-compose.yml` — skeleton yang menjalankan 3 instance `app` + 1 `nginx` sebagai LB.
- `load_test.py` — skeleton script pengirim request konkuren untuk menguji distribusi beban.

### Langkah Kerja

1. Lengkapi `# TODO` di `app/app.py` (kembalikan `INSTANCE_ID` dari environment variable di response).
2. Lengkapi `# TODO` di `nginx/nginx.conf` (buat `upstream` block berisi 3 backend, gunakan di `proxy_pass`).
3. Jalankan:
   ```bash
   docker compose up --build
   ```
4. Lengkapi `load_test.py` untuk mengirim **N request konkuren** (mis. 300 request, 30 thread) ke `http://localhost:8080/`, lalu hitung berapa kali masing-masing instance (`app1`/`app2`/`app3`) menangani request — buktikan beban **terdistribusi**, bukan selalu ke satu instance saja.
5. **Simulasikan scale-up manual**: tambah 1 instance lagi (`app4`) di `docker-compose.yml` + `nginx.conf`, restart, ulangi load test, bandingkan distribusi beban.
6. **Simulasikan Vertical Scaling** untuk perbandingan: jalankan **1 instance saja** tapi beri batas resource lebih besar (`docker run --cpus=2 --memory=1g ...` atau field `deploy.resources` di compose), lakukan load test yang sama, catat latensi/kegagalan dibanding skenario horizontal 3 instance.

## Analisis yang Wajib Ditulis di `README.md`

1. Bukti distribusi beban (angka request per instance) dari load test horizontal.
2. Perbandingan hasil **Horizontal Scaling (3-4 instance kecil)** vs **Vertical Scaling (1 instance besar)** — mana yang lebih tangguh untuk skenario *thundering herd* seperti TicketGo, dan kenapa.
3. Jelaskan **keterbatasan simulasi ini** dibanding *auto-scaling* cloud sungguhan (mis. AWS Auto Scaling Group): di sini kalian menambah instance **manual**, sedangkan cloud asli menambah/mengurangi instance **otomatis berdasarkan metrik** (CPU, jumlah request) tanpa campur tangan manusia. Jelaskan komponen apa yang dibutuhkan agar proses manual kalian bisa jadi otomatis (mis. metric collector + auto-scaler + health check).

## Jawaban Analisis
1. Pada load test dengan 3 instance (300 request, concurrency 30), Nginx membagi beban secara merata sempurna: app1, app2, dan app3 masing-masing menangani 100 request (33,3% per instance), selesai dalam 1,00 detik tanpa satu pun baris ERROR. Hasil ini sesuai dengan algoritma default Nginx, yaitu round-robin, yang menggilir request ke setiap backend secara berurutan. Setelah scale-up ke 4 instance dengan menambahkan app4 pada docker-compose.yml dan nginx.conf, distribusi otomatis menyesuaikan menjadi 75 request per instance (25%) dan waktu selesai sedikit membaik menjadi 0,94 detik. Artinya Load Balancer langsung mengenali instance baru dan membagi beban ke sana tanpa perubahan kode aplikasi, sehingga beban per instance turun dari 100 menjadi 75 request dan tidak ada satu instance pun yang menjadi titik kemacetan.
2. Pada skenario vertical scaling (1 instance dengan resource diperbesar), seluruh 300 request ditangani app1 dan selesai dalam 4,10 detik, sedangkan horizontal scaling dengan 3 instance selesai dalam 1,00 detik (sekitar 4,1 kali lebih cepat) dan dengan 4 instance dalam 0,94 detik (sekitar 4,4 kali lebih cepat). Dari hasil ini, horizontal scaling lebih tangguh untuk skenario thundering herd seperti TicketGo. Pertama, kapasitas paralel benar-benar bertambah karena setiap instance memiliki proses dan antrean koneksinya sendiri, sedangkan pada vertical scaling semua request tetap berebut di satu proses; menambah CPU dan RAM juga belum tentu mempercepat aplikasi, misalnya server Python satu proses yang dibatasi GIL tidak memanfaatkan core tambahan secara optimal (penyebab pastinya perlu diverifikasi, misalnya lewat docker stats). Kedua, satu instance besar adalah single point of failure: jika ia mati atau kehabisan koneksi, seluruh layanan ikut mati seperti yang dialami TicketGo, sementara pada horizontal instance lain masih dapat melayani request jika health check dikonfigurasi. Ketiga, mesin tunggal memiliki batas fisik dan biaya yang naik tidak linear, sedangkan horizontal dapat terus ditambah dengan instance kecil yang murah dan bersifat elastis, yaitu bisa ditambah saat lonjakan dan dikurangi setelahnya. Sebagai catatan, peningkatan dari 3 ke 4 instance hanya sekitar 6%, lebih kecil dari peningkatan kapasitas teoritis 33%, karena seluruh instance, Nginx (dengan worker_processes 1), dan script load test berbagi CPU laptop yang sama sehingga bottleneck bergeser ke Nginx dan mesin host. Skala uji yang hanya 300 request juga belum memunculkan kegagalan pada skenario mana pun, sehingga perbedaan baru terlihat pada waktu selesai.
3. Simulasi TicketGo masih menggunakan proses scaling secara manual melalui Docker Compose, yaitu dengan menambahkan instance baru dan mendaftarkannya ke konfigurasi nginx. Sistem juga belum memiliki monitoring otomatis untuk mamntau penggunaan CPU, memori, dan jumlah request, serta belum memiliki mekanisme auto-scaler dan health check. Berbeda dengan AWS Auto Scaling Group yang dapat menambahkan atau mengurangi instance secara otomatis berdasarkan metrik tertentu, simulasi ini masih membutuhkan camput tangan administrator. Agar dapat berjalan otomatis, diperlukan komponen seperti metric collector untuk mengumpulkan data, auto-scaler untuk menentukan kebutuhan scaling, health check untuk memeriksa kondisi instance, serta container orchestrator untuk mengelola jumlah instance

## Struktur Submission

```
tugas-10-arsitektur-cloud-skalabel/
├── README.md
├── JURNAL.md
├── docker-compose.yml
├── app/
│   └── app.py
├── nginx/
│   └── nginx.conf
├── load_test.py
└── bukti/          # Output load test (horizontal vs vertical), screenshot docker compose ps
```

## Rubrik Penilaian (Tugas 10)

| Komponen | Bobot | Kriteria |
|---|---|---|
| LB & multi-instance berjalan | 30% | Nginx berhasil mendistribusikan request ke ≥3 instance berbeda |
| Load test & bukti distribusi | 25% | Angka konkret request per instance, bukan klaim tanpa data |
| Analisis Horizontal vs Vertical | 25% | Perbandingan berbasis hasil eksperimen sendiri, bukan teori generik |
| Analisis keterbatasan vs auto-scaling nyata | 10% | Paham perbedaan simulasi manual vs mekanisme otomatis di cloud asli |
| Proses & kontribusi kelompok | 10% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya konsep umum load balancing ke AI; **tidak boleh** meminta AI menuliskan isi `# TODO` di `app/app.py`, `nginx/nginx.conf`, atau `load_test.py`. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib mencatat apa yang terjadi jika satu instance `app` dimatikan saat load test berjalan (jalankan skenario ini dan catat hasilnya, jangan cuma diklaim tanpa data).
