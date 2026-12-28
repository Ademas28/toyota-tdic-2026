# Toyota TDIC 2026 · Suara Samping dan empat alternatif inovasi

**Ademas Fazri Sunaryo · Teknik Elektro, Institut Teknologi Sepuluh Nopember · Angkatan 2024 · NIM 5022241066**

## Empat alternatif inovasi

Bandingkan pemeriksa kait konektor, perekam aki 12 V, audit energi pneumatik, dan pendinginan lokal kabin.

- [Ringkasan ide dan biaya](./Alternatif-TDIC/Empat-Ide-TDIC.pdf) · [Ilustrasi konsep](./Alternatif-TDIC/Konsep.png)
- [Galeri dan kalkulator](./Alternatif-TDIC/Galeri-dan-Kalkulator.html) · [Artikel dan gambar asli](./Alternatif-TDIC/Sumber/Gambar-dan-Artikel.md)

Unduh berkas HTML lalu buka di peramban untuk menggunakan kalkulator. Gambar asli dari penerbit memerlukan koneksi internet.

## Suara Samping · Bisakah mobil mendengar motor yang menyelip lebih dini?

| Untuk | Dokumen |
|---|---|
| Presentasi TDIC | [PowerPoint 15 slide dengan catatan pembicara](./TDIC-Suara-Samping.pptx) · [Versi PDF](./TDIC-Suara-Samping.pdf) |
| Memeriksa hasil sintetis slide 8 | [Cara membaca simulasi](./Simulasi/README.md) · [Python](./Simulasi/cek_arah.py) · [CSV](./Simulasi/hasil_sintetis.csv) |
| Ringkasan satu halaman | [Mini-essay A4](./Mini-Essay-Suara-Samping.pdf) |
| Membaca bukti | [Kajian 10 studi inti](./LITERATURE_REVIEW.md) · [Matriks 35 karya](./Literature_Matrix.xlsx) · [BibTeX](./REFERENCES.bib) |
| Menjelaskan pembeda di hadapan juri | [Celah penelitian](./RESEARCH_GAP.md) · [Usulan kontribusi dan tanya jawab](./NOVELTY.md) |
| Menjalankan penelitian | [Protokol pengujian](./METHODOLOGY.md) · [Kalkulator dan lembar hasil](./Kalkulator-Uji-Motor-TDIC.xlsx) |

Nomor R01–R35 pada deck mengikuti matriks literatur. PDF rencana awal dan mini-essay memiliki penomoran sumber sendiri. Ilustrasi lalu lintas dibuat khusus untuk proposal dan tidak berasal dari uji jalan. Lambang ITS bersumber dari halaman 3 materi technical meeting. Template dan contoh asli tetap terpisah dari proposal.

**Toyota TDIC 2026 · IN CAR · Rencana riset lima bulan · Diperbarui 28 Desember 2026**

Bayangkan mobil berhenti dalam antrean. Sebuah motor mendekat dari belakang, tertutup mobil lain, lalu menyelip di kiri. Kita ingin tahu apakah suara motor bisa memberi tahu pengemudi **dari sisi mana motor datang dan berapa detik lebih awal** dibandingkan kamera saja.

**Status proyek** — Kajian literatur, proposal dan 300 kasus simulasi arah suara sudah dikerjakan. Pada skenario dua sumber, memilih suara dominan dapat menghasilkan sisi yang keliru. Belum ada rekaman lapangan, model motor terlatih, atau pengujian fisik. Target dan manfaat masih harus diukur pada kendaraan.

| Dokumen | Kapan dibuka |
|---|---|
| [Rencana uji, PDF 5 halaman](./Rencana-Uji-Motor-TDIC.pdf) | Untuk melihat denah sensor, metode, dan 17 sumber awal. |
| [Kalkulator dan matriks pengujian, Excel](./Kalkulator-Uji-Motor-TDIC.xlsx) | Untuk mengganti asumsi biaya dan kecepatan, mencatat 160 lintasan, lalu membandingkan hasil. |
| Materi technical meeting dan template presentasi TDIC (berkas lokal) | Untuk mengecek kriteria penilaian dan batas anggaran proposal. |

## Apa yang sudah diteliti?

Rujukan terbaru yang ditemukan dalam penelusuran ini berasal dari **2026**. Dua studi 2026 di bawah tersedia sebagai pracetak (*preprint*) di arXiv. Keduanya membahas bagian berbeda dari rancangan ini. Belum ada bukti dari kedua studi tersebut bahwa konfigurasi kita efektif untuk motor yang menyelip di Indonesia.

| Tahun | Rujukan | Implikasi untuk prototipe |
|---|---|---|
| 16 Desember 2026 | Seegert & Betz, [Hearing the Vehicle’s Shadow](https://arxiv.org/abs/2612.26433) | Bodi mobil mengubah kekuatan dan waktu tiba suara. Uji respons kiri dan kanan setelah mikrofon terpasang pada mobil. |
| 14 November 2026 | Liu dkk., [AcousticBEV](https://arxiv.org/abs/2611.19381) | Dengan 32 mikrofon, F1 lokalisasi arah dan jarak mencapai 47,7% pada skenario mudah dan 45,1% pada skenario sulit. Mulai dari prediksi sisi kiri atau kanan saja. |
| 2021 | Jiang dkk., [Adding Ears to Intelligent Connected Vehicles](https://doi.org/10.1049/itr2.12091) | Penelitian enam mikrofon di atap menggunakan peta HD. Kita perlu menguji susunan tiga per sisi tanpa bantuan peta. |
| 2021 | Schulz dkk., [Hearing What You Cannot See](https://arxiv.org/abs/2007.15739) | Di tikungan terhalang dengan mobil pengamat diam, audio mencapai akurasi setara lebih dari satu detik sebelum detektor visual. Ukur ulang manfaatnya untuk motor yang menyelip. |
| 2017 | Ford, [paten US9598076B1](https://patents.google.com/patent/US9598076B1/en) | Kombinasi audio dan video untuk mendeteksi motor yang menyelip sudah pernah dijelaskan. Hindari klaim sebagai pencetus pertama. |

**Peluang kontribusi** — Ukur kapan audio membantu pada motor lokal yang suaranya berbeda, berapa tambahan waktu yang diperoleh pada tingkat alarm palsu yang sama, dan apakah enam mikrofon sepadan dengan biayanya dibanding dua.

**Batas klaim** — Banyaknya motor belum membuktikan LiDAR gagal. Objek bisa saling menutupi, sedangkan perangkat lunak bisa kehilangan jejak. Mikrofon pasif juga bisa melewatkan motor senyap atau salah memilih motor yang lebih keras tetapi lebih jauh. Uji ini menilai peringatan dini. Kemampuan menggantikan pengukuran jarak dan geometri 3D LiDAR berada di luar cakupan.

## Rencana lima bulan

| Waktu | Pekerjaan | Hasil yang diharapkan |
|---|---|---|
| Bulan 1 | Pinjam kamera, rekam 8–12 lintasan dengan dan tanpa penghalang. Cek apakah suara terdengar sebelum kamera mengenali motor. | Putuskan apakah ada keterlambatan visual yang layak diteliti sebelum membeli alat. |
| Bulan 2 | Pasang dan kalibrasi mikrofon serta kamera. Uji sumber suara di titik yang diketahui di kedua sisi. | Denah posisi, rekaman tersinkron, dan catatan pengaruh bodi mobil. |
| Bulan 3 | Rekam 160 lintasan utama dan rekaman kontrol tanpa motor menyelip. | Data berlabel waktu, sisi, kondisi visual, unit motor, dan sesi. |
| Bulan 4 | Latih model, tentukan ambang pada data validasi, lalu bandingkan empat konfigurasi pada rekaman uji yang sama. | Tabel keberhasilan, waktu peringatan, salah sisi, dan alarm palsu. |
| Bulan 5 | Uji motor ketiga yang senyap, mobil bergerak pelan, lalu dua motor bersamaan. Ubah satu faktor tiap percobaan. | Laporan batas kemampuan dan rekomendasi jumlah mikrofon. |

Gunakan lintasan tertutup dengan pengawas dan pengendara terlatih. Letakkan penghalang di luar jalur motor. Selama eksperimen, rekam keluaran untuk dianalisis tanpa mengendalikan kendaraan atau mengarahkan pengendara berdasarkan prediksi.

## Susunan sensor dan pemrosesan

```text
                DEPAN
          L1 ● ┌───────┐ ● R1
          L2 ● │ MOBIL │ ● R2
          L3 ● └───────┘ ● R3
                ↙     ↘
             dua kamera
               BELAKANG
```

1. **Rekam suara.** Tempatkan tiga mikrofon di tiap tepi atap. Gunakan satu antarmuka dengan satu clock untuk enam kanal PCM 48 kHz. Matikan gain otomatis dan pasang pelindung angin.
2. **Kalibrasi.** Ukur jarak antarmikrofon. Untuk pasangan berjarak 1,8 m, batas beda waktu jalur langsung sekitar 1,8 / 343 = 5,25 ms atau 252 sampel. Bandingkan dengan pulsa uji dari kiri dan kanan. Catat pengaruh bodi, pantulan, dan pergeseran waktu antarsesi.
3. **Kenali suara dan sisinya.** Mulai dengan fitur spektrum MFCC dan pengklasifikasi SVM. Bandingkan energi kiri dan kanan dengan estimasi beda waktu tiba menggunakan [GCC-PHAT dan SRP-PHAT](https://pmc.ncbi.nlm.nih.gov/articles/PMC11557718/). Izinkan keluaran “ragu” saat bukti lemah.
4. **Gabungkan dengan kamera.** Arahkan dua kamera serong ke belakang. Gunakan detektor visual yang sama untuk semua varian kamera. Catat dugaan dini dari audio dan konfirmasi visual secara terpisah. Kamera tetap bisa mendeteksi motor senyap.
5. **Buat acuan independen.** Letakkan kamera ketiga di titik tinggi di luar mobil agar seluruh lintasan terlihat. Sinkronkan audio dan video dengan penanda cahaya dan suara di awal serta akhir sesi. Kamera acuan hanya untuk pelabelan.

## Cara menguji dan mengambil keputusan

**Matriks utama** — Mobil diam dengan mesin menyala. Jalankan satu motor per lintasan. Kombinasi 2 unit motor × 2 sisi × 2 kecepatan relatif (10 dan 20 km/jam) × 2 kondisi visual (terbuka dan terhalang) × 10 ulangan menghasilkan **160 lintasan**, masing-masing 80 per kondisi visual. Acak urutan dan catat jarak samping, bukaan gas, angin, dan kebisingan.

**Pelatihan** — Latih pada motor A, uji pada B, lalu balik. Pisahkan sesi validasi dari sesi latih. Simpan seluruh cuplikan satu lintasan dalam kelompok yang sama. Dua unit cukup untuk uji awal. Bila mesin dan knalpot sama-sama berbeda, pengaruh knalpot saja belum bisa disimpulkan.

**Pembanding** — Evaluasi kamera saja, enam mikrofon saja, kamera dengan dua mikrofon belakang L3–R3, dan kamera dengan enam mikrofon. Tetapkan ambang tiap varian pada data validasi dengan batas alarm palsu yang sama. Bekukan ambang sebelum membuka hasil uji.

**Pengukuran** — Gunakan garis sejajar bumper belakang mobil. Kamera acuan mencatat saat roda depan motor melewatinya. Ambil waktu peringatan pertama dengan sisi benar dalam tiga detik sebelum garis.

- Waktu tersisa = waktu melintasi garis − waktu keluaran peringatan yang benar.
- Manfaat bersih = waktu tersisa sistem gabungan − waktu tersisa kamera. Angka positif berarti sistem gabungan lebih dini.
- Ukuran utama = proporsi **seluruh lintasan** dengan sisi benar setidaknya 0,5 detik sebelum garis. Laporkan kegagalan, salah sisi, dan kasus hanya satu sistem berhasil. Hitung median selisih waktu pada pasangan yang sama-sama berhasil.
- Rekam minimal tiga jam kontrol terpisah tanpa motor menyelip. Sertakan klakson, motor diam yang digeber, motor menjauh, dan kendaraan lain. Gabungkan alarm di sisi sama dengan sela kurang dari satu detik. Bagi jumlah alarm dengan jam kontrol.

**Contoh simulasi** — Pada 20 km/jam, motor mendekat 5,56 m/s. Jika audio memicu pada 10 m dan kamera pada 7 m, dengan latensi audio 0,10 detik lebih lama, keunggulan bersihnya sekitar 0,44 detik. Saat memakai waktu keluaran sistem yang sesungguhnya, latensi sudah tercakup.

**Uji sensitivitas** — Pada tab Waktu, ubah B8 dari 200 menjadi 350 ms untuk memodelkan tiga jendela 250 ms dengan langkah 50 ms yang diisi dari nol. Selisih turun menjadi 0,29 detik sebelum komputasi tambahan. Pada 640 ms manfaat waktu habis jika latensi kamera tetap 100 ms. Keunggulan relatif dan batas waktu tersisa 0,5 detik adalah dua ukuran berbeda.

**Keputusan awal** — Lanjutkan bila pada kondisi terhalang sistem gabungan menaikkan proporsi deteksi tepat waktu minimal **10 poin persentase** terhadap kamera dengan maksimal **1 alarm palsu per jam**. Pada 80 lintasan terhalang, ini setara dengan sedikitnya 8 keberhasilan tambahan bersih. Periksa hasil per motor, ketidakpastian antarsesi, dan penurunan pada kondisi terbuka. Ambang ini untuk seleksi riset awal. Jika dua kanal memberi manfaat setara, pilih dua. Jika audio tidak membantu, laporkan kondisi kegagalannya.

## Anggaran dan cara memakai Excel

| Skenario | Estimasi termasuk cadangan 10% |
|---|---:|
| Dua kamera saja | Rp3.242.800 |
| Dua kamera + dua mikrofon | Rp10.629.300 |
| Dua kamera + enam mikrofon | Rp14.017.300 |
| Dua kamera + enam mikrofon, antarmuka audio dipinjam | Rp8.324.800 |

Plafon TDIC Rp15 juta. Sisa skenario enam mikrofon dengan pembelian antarmuka sebesar Rp982.700. Asumsi pinjam kendaraan, laptop, ponsel referensi, dan lokasi uji. Verifikasi harga serta ketersediaan sebelum membeli. Perangkat yang dianggarkan untuk prototipe di kondisi kering.

1. Buka tab **Biaya** dan **Waktu** untuk mengubah asumsi di sel biru. Lihat rujukan harga di **Sumber**.
2. Di **Lintasan**, isi ID sesi dan detik tersisa untuk tiap sistem. Gunakan angka 0–3 untuk sisi benar, `X` bila gagal, dan kosong hanya bila belum diuji. Catat salah sisi di kolom terakhir.
3. Di **Ringkasan**, isi durasi kontrol negatif dan jumlah alarm palsu. Cek bahwa kedua kondisi masing-masing sudah memuat 80 hasil per sistem sebelum membandingkan selisih.

**Langkah pertama saat melanjutkan proyek** — Coba 8–12 lintasan awal dengan kamera pinjaman dan audio sederhana. Pastikan kedua sisi tercakup dengan baik. Jika kamera sudah konsisten memberi waktu cukup, tinjau lagi skenario masalah sebelum membeli enam mikrofon.
