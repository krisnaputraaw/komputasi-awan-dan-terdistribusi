# Jurnal Proses — Tugas 11

## Pemilihan skenario otomasi

- Skenario dipilih & alasan: Skenario yang dipilih adalah Health Check Periodik, yaitu pemantauan service Python HTTP Server pada port 8080 setiap lima detik menggunakan curl. hasil pemeriksaaan dicatat dalam file provision.log. oengujian dilakukan dengan menghentikan service pada pemeriksaan keempat untuk mensimulasikan gangguan dan menjalankannya kembali pada pemeriksaan kedelapan sebagai simulasi pemulihan. Skenario ini dipilih karena mudah diterapkan, tidak membutuhkan banyak tools, serta dapat menunjukkan proses pemantauan kondisi service secara otomatis tanpa pemeriksaan manual.

## Kendala saat build/run

- Saat menjalankan container pertama kali, terjadi konflik nama container karena nama foodgo-vm sudah digunakan oleh container sebelumnya. Kendala diselesaikan dengan memeriksa dan menghapus container lama sebelum menjalankan container kembali.

- Saat pertama kali menjalankan container, muncul error exec ./provision.sh: no such file or directory. Hal ini menunjukkan script belum berhasil dijalankan melalui ENTRYPOINT. Setelah dilakukan pengecekan dan penyesuaian, container berhasil menjalankan script provisioning.

- Proses build Docker image menggunakan Ubuntu 22.04 berhasil diselesaikan tanpa error. Container juga berhasil dijalankan dan dapat melakukan health check secara periodik.

## Bukti otomasi berjalan

- Docker image foodgo-custom-vm berhasil dibangun menggunakan base image Ubuntu 22.04.
- Container berhasil menjalankan provision.sh secara otomatis saat startup.
- Service dummy berupa Python HTTP Server berhasil dijalankan pada port 8080.
- Sistem berhasil mendeteksi kondisi service normal pada pemeriksaan awal.
- Pada pemeriksaan ke-4, dilakukan simulasi crash dengan mematikan service. Sistem berhasil mendeteksi kondisi tersebut dan mencatat peringatan bahwa service tidak merespons.
- Pada pemeriksaan ke-8, service berhasil dinyalakan kembali melalui simulasi recovery. Health check kembali menunjukkan status service sehat hingga pemeriksaan berikutnya.
- Hasil pengujian dapat dilihat melalui output docker logs -f foodgo-vm. Dokumentasi screenshot disimpan di folder bukti/.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| --- | --- | --- | --- | --- |
| 6 Desember 2026 | ChatGPT | Bagaimana langkah pengujian Docker setelah Docker image berhasil dibangun? | Memberikan gambaran tahapan pengujian, mulai dari menjalankan container, memeriksa status container, hingga melihat hasil log otomasi. | Perintah pengujian dijalankan sendiri melalui PowerShell dan hasilnya diperiksa berdasarkan output Docker. |
| 6 Desember 2026 | ChatGPT | Meminta penjelasan mengenai pembagian tanggung jawab antara pengguna dan penyedia layanan pada model IaaS | Mendapatkan gambaran mengenai pengelolaan infrastruktur, sistem operasi, runtime, dan aplikasi pada IaaS | Digunakan sebagai referensi untuk menjelaskan alasan skenario yang dikerjakan termasuk dalam model IaaS. |
