# Jurnal Proses — Tugas 10

## Setup Nginx & multi-instance

Pada tahap awal, dilakukan konfigurasi Nginx sebagai Load Balancer untuk mendistribusikan request ke tiga instance aplikasi, yaitu app1, app2, dan app3.

Nginx menggunakan konfigurasi upstream dengan metode Round Robin. Setiap instance menjalankan aplikasi yang sama, tetapi memiliki INSTANCE_ID berbeda agar request yang diterima dapat diidentifikasi.

Kendala saat konfigurasi:

- Docker Engine sempat tidak dapat diakses karena Docker Desktop belum berjalan.
- Setelah Docker Desktop berhasil dijalankan, seluruh container dapat berjalan dengan normal.
- Muncul peringatan bahwa atribut version pada Docker Compose sudah tidak digunakan pada versi terbaru. Peringatan tersebut tidak mengganggu proses menjalankan container.

## Hasil Load Test Horizontal (3 instance)

Pengujian dilakukan menggunakan 300 request dengan concurrency sebanyak 30 thread.

Hasil pengujian:

Instance Jumlah Request Persentase

---

app1 100 33,33%
app2 100 33,33%
app3 100 33,33%
**Total** **300** **100%**

Waktu penyelesaian: 1,00 detik.

Berdasarkan hasil pengujian, seluruh instance mendapatkan jumlah request yang sama. Hal ini menunjukkan bahwa Nginx berhasil mendistribusikan beban secara merata menggunakan metode Round Robin.

## Hasil Setelah Scale-up (4 instance)

Pada tahap ini dilakukan penambahan satu instance aplikasi, yaitu
`app4`, melalui Docker Compose. Konfigurasi Nginx juga diperbarui agar
`app4` dapat menerima request.

Pengujian kembali dilakukan menggunakan 300 request dengan concurrency sebanyak 30 thread.

Hasil pengujian:

Instance Jumlah Request Persentase

---

app1 75 25%
app2 75 25%
app3 75 25%
app4 75 25%
**Total** **300** **100%**

**Waktu penyelesaian:** 0,94 detik.

Setelah penambahan instance, jumlah request yang diterima setiap aplikasi berkurang dari 100 menjadi 75 request. Hal ini menunjukkan bahwa penambahan instance memungkinkan beban kerja dibagi ke lebih banyak backend.

## Hasil Vertical Scaling (1 instance besar)

Hasil pengujian menunjukkan bahwa seluruh 300 request berhasil diarahkan ke satu instance dengan waktu penyelesaian 4,10 detik. Dibandingkan pengujian horizontal scaling, waktu penyelesaian vertical scaling lebih lama. Hal ini menunjukkan bahwa pada konfigurasi dan beban pengujian ini, penggunaan beberapa instance dengan load balancer memberikan hasil yang lebih baik dibandingkan mengandalkan satu instance dengan resource lebih besar.

## Log Penggunaan AI (Level 2)

> Wajib diisi sesuai kebijakan Level 2 di [`../RUBRIK-UMUM.md`](../RUBRIK-UMUM.md). Tulis "Tidak memakai AI" pada baris pertama jika memang tidak dipakai. Hanya untuk brainstorming ide/outline — bukan untuk kode/analisis/teks akhir.

| Tanggal | Tool AI | Prompt yang diberikan | Ringkasan saran/ide AI | Bagaimana diolah jadi tulisan/kode sendiri |
| ---| --- | --- | --- | --- |
| 01-12-2026 | ChatGPT | Brainstorming mengenai konsep load balancing dan perbedaan horizontal scaling dengan vertical scaling | mendapat gambaran mengenai distribusi beban dan penambahan kapasitas server | digunakan sebagai bahan pemahaman awal, kemudian disesuaikan dengan hasil diskusi kelompok |
<<<<<<< HEAD
| 01 Desember 2026 | ChatGPT | Meminta penjelasan mengenai konsep dasar cloud computing dan scalable cloud architecture | Mendapatkan pemahaman tentang cloud computing serta kemampuan sistem menyesuaikan kapasitas ketika jumlah pengguna meningkat | Digunakan sebagai dasar pemahaman sebelum menganalisis arsitektur cloud pada tugas |
| 01 Desember 2026 | ChatGPT |	Meminta penjelasan mengenai perbedaan vertical scaling dan horizontal scaling beserta contohnya | Memahami perbedaan peningkatan spesifikasi satu server dengan penambahan beberapa server untuk menangani beban kerja | Penjelasan disusun kembali menggunakan bahasa sendiri dan disesuaikan dengan kebutuhan analisis tugas |
=======
| 01-12-2026 | Claude | Diskusi mengenai cara menganalisis hasil pengujian load balancing serta hal-hal yang perlu diperhatikan ketika membandingkan penggunaan beberapa instance dengan satu instance yang memiliki resource lebih besar. | Mendapat gambaran mengenai pentingnya melihat pemerataan jumlah request, performa setiap skenario, serta hubungan jumlah instance dengan kemampuan menangani lonjakan pengguna. | Digunakan sebagai bahan pemahaman awal dalam menyusun analisis berdasarkan hasil load test kelompok, kemudian dikembangkan dengan membandingkan data pengujian horizontal dan vertical scaling.|
>>>>>>> 3630914737ccb32b7597b1518ca805634c8e602d
