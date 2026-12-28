# Celah penelitian yang bisa diuji

**Pertanyaan** — Pada mobil diam dengan mesin hidup, apakah audio membantu menentukan sisi kedatangan motor sebelum mencapai bumper belakang, ketika sebagian lintasannya terhalang?

[Daftar bukti R01–R35](./Literature_Matrix.xlsx) · [Kajian inti](./LITERATURE_REVIEW.md)

| Pertanyaan | Yang sudah diketahui | Bukti yang masih dibutuhkan | Cara membantah hipotesis |
|---|---|---|---|
| Apakah suara memberi waktu tambahan? | R01 menunjukkan keuntungan waktu di tikungan. R27 mengukur deteksi visual motor. | Selisih waktu pada lintasan motor yang sama, di sisi mobil dengan pandangan terbuka dan tertutup. | Kamera sudah tepat waktu atau alarm audio salah terlalu sering. |
| Apakah perlu enam kanal? | R01 menguji subset kanal. R31 memakai enam mikrofon dengan peta HD. | Efek empat kanal tambahan ketika pasangan belakang, kamera, dan sesi tetap sama. | Dua kanal memberi hasil praktis serupa. Hitung keuntungan setiap tambahan peringatan terhadap biaya. |
| Apakah suara sesuai dengan sisi yang benar? | R03 dan R04 menunjukkan peran bodi dan kalibrasi. R34 menunjukkan tantangan motor senyap. | Uji sumber jauh yang keras berlawanan dengan motor lokal yang lebih dekat. | Sistem mengikuti suara yang paling keras atau mengabaikan motor listrik. |
| Apakah informasi audio layak dipercaya saat visual lemah? | R21 dan R23 mendukung fusi. R29 dan R30 menguji kegagalan sensor lain. | Perbandingan fusi sederhana dengan syarat konsistensi arah pada anggaran alarm sama. | Aturan konsistensi menambah latensi sehingga manfaat waktu hilang. |
| Bagaimana jika dua motor bersamaan? | R16 menangani dua bunyi sekelas pada data sintetis dalam ruangan. | Uji terpisah untuk sumber di sisi berlainan dan di sisi yang sama. | Satu sisi yang terdeteksi tidak membuktikan jumlah motor. |

## Batas kontribusi

[Paten Ford](https://patents.google.com/patent/US9598076B1/en) sudah menjelaskan pengaitan ciri audio dan gambar motor menyelip. [Permohonan paten helm](https://patents.google.com/patent/US20260240276A1/en) juga membahas bunyi mesin dan arah. Kajian ini tidak menyimpulkan kelayakan paten atau kebebasan beroperasi.

Celah yang paling defensibel dalam korpus ini adalah **menguji tambahan peringatan tepat waktu pada tingkat alarm yang dibatasi, sekaligus mengukur berapa banyak mikrofon yang diperlukan**. Klaim dibatasi pada dua unit dan konfigurasi yang diuji. Kepadatan lima sampai sepuluh motor, hujan lebat, respons pengemudi, dan dampak kecelakaan memerlukan penelitian lanjutan.

## Urutan keputusan

1. Cari keterlambatan kamera yang benar-benar muncul tanpa mempersempit jangkauan kamera.
2. Periksa apakah arah suara yang benar stabil sebelum motor tampak. Bedakan awal bunyi yang terdengar dari deteksi algoritma.
3. Uji manfaat fusi, lalu bandingkan dua dengan enam kanal. Jika kamera menang, laporkan itu sebagai hasil.
4. Baru setelah itu perluas ke mobil bergerak dan sumber bersamaan. Catat konfigurasi dan lokasi yang gagal agar hasil dapat direplikasi.
