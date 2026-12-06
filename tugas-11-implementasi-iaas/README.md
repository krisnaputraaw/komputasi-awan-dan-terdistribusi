# Tugas 11 (Pekan 11) — Implementasi IaaS

**Materi terkait:** Infrastructure as a Service (IaaS).

## Studi Kasus

Sebuah perusahaan butuh **server Linux kustom** untuk menjalankan script otomasi internal (mis. backup rutin, pembersihan log, health check) dengan **biaya minimal**.

## Analisis yang Wajib Ditulis di `README.md`

1. Jelaskan mengapa skenario ini termasuk **IaaS** (bukan PaaS/SaaS) — kaitkan dengan siapa yang bertanggung jawab mengelola apa (OS, runtime, aplikasi) di model IaaS.
2. Jelaskan **perbedaan Docker container vs VM sungguhan** (isolasi kernel, overhead, use case mana yang lebih cocok untuk container vs VM) — dan kapan simulasi Docker ini **tidak cukup** merepresentasikan IaaS asli (mis. jika perusahaan butuh kernel Linux custom atau OS berbeda dari host).
3. Estimasi kasar: jika ini benar-benar di-deploy ke VM cloud (mis. AWS EC2 t2.micro Free Tier), instance seperti apa yang dibutuhkan dan berapa biayanya jika keluar dari batas free tier?

## Jawaban Analisis

1. Seknario ini termasuk model Infrastructure as a Service (IaaS) karena pengguna diberikan mesin dengan sistem operasi Ubuntu 22.04 yang masih kosong dan harus mengelola kebutuhan di dalamnya secara mandiri mulai dari instalasi paket curl dan python3, pembuatan Dockerfile, penyusunan script provision.sh, hingga pengaturan service dan monitoring. Hal in berbeda dengan PaaS yang sudah menyediakan lingkungan aplikasi dan SaaS yang menyediakan aplikasi siap pakai.

2. Docker container lebih ringan dan cepat dijalankan karena menggunakan kernel yang sama dengan host, sedangkan Virtual Machine (VM) memiliki sistem operasi dan kernel sendiri sehingga memberikan isolasi yang lebih kuat. Pada percobaan ini, container dapat berjalan dalam waktu sekitar datu detik dan tetap aktif meskipun service python dihentikan. Namun, docker belum sepenuhnya merepresentasikan VM sungguhan terutama dalam hal isolasi keamanan, pengelolaan kernel dan fitur infrastruktur cloud seperti VPC, EBS, serta auto-scaling.

3. Untuk deployment ke AWS EC2, sistem ini cukup menggunakan instance t2.micro atau t3.micro dengan 1vCPU, RAM 1GiB, Ubuntu server 22.04, dan penyimpanan EBS sebesar 8gb. Estimasi biaya penggunaan di luar free tier sekitar 200rb per bulan termasuk biaya instance, penyimpanan, dan IP publik. sementara itu, simulasi menggunakan Docker secara lokal tidak memerlukan biaya penyewaan cloud.


## Struktur Submission

```
tugas-11-implementasi-iaas/
├── README.md      # Analisis IaaS + perbedaan Docker vs VM
├── JURNAL.md
├── Dockerfile
├── provision.sh
└── bukti/          # Bukti otomasi berjalan (log, screenshot)
```

## Rubrik Penilaian (Tugas 11)

| Komponen | Bobot | Kriteria |
|---|---|---|
| `Dockerfile` valid & ter-build | 20% | Image berhasil dibangun dari base OS penuh |
| Script otomasi benar-benar berfungsi | 35% | Bukti nyata (log/screenshot) otomasi berjalan sesuai skenario dipilih |
| Analisis IaaS & keterbatasan simulasi Docker | 30% | Paham perbedaan container vs VM, bukan sekadar definisi |
| Proses & kontribusi kelompok | 15% | `JURNAL.md`, commit history |

## Batasan Penggunaan AI (Level 2)

Kebijakan **Level 2 (AI Assisted Idea Generation & Structuring)** berlaku — lihat [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Boleh bertanya opsi skenario otomasi apa saja yang umum dipakai; **tidak boleh** meminta AI menuliskan isi `provision.sh` atau `Dockerfile` secara lengkap. Catat pemakaian AI di "Log Penggunaan AI" pada `JURNAL.md`.

- `JURNAL.md` wajib menjelaskan fungsi tiap bagian `provision.sh` yang kalian tulis, termasuk apa yang terjadi jika salah satu baris dihapus (coba sendiri dan catat hasilnya).
