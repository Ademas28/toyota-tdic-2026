# Kajian literatur · Suara Samping

**Ademas Fazri Sunaryo · Teknik Elektro ITS · TDIC IN CAR · 28 Desember 2026**

Pertanyaan utama adalah kapan suara membantu mendeteksi motor yang mendekat dari belakang ketika pandangan kamera terhalang. Dua ukuran menentukan manfaatnya, yaitu waktu yang tersedia dan jumlah peringatan yang salah.

## Cara membaca bukti

Penelusuran terarah atas publikasi dan pracetak memakai arXiv, laman penerbit, prosiding, dan Google Patents. Kelompok kata kunci mencakup *on-board acoustic vehicle localization*, *motorcycle exhaust classification*, *SRP-PHAT bandwidth*, *overlapping same-class SELD*, *audio-visual vehicle tracking*, *sensor failure fusion*, dan *lane-splitting motorcycle*. Karya dipilih bila memberi data kendaraan, metode yang dapat diuji, atau pembanding visual. Versi ulang makalah yang sama dihitung sekali. Dua karya berjudul BEVFusion merupakan penelitian berbeda.

[Matriks](./Literature_Matrix.xlsx) memuat 35 karya dalam enam kelompok. Sepuluh kajian di bawah memakai bagian metode, data, atau hasil yang relevan dari teks lengkap. Untuk 25 lainnya, kesimpulan dibatasi pada abstrak atau ringkasan penerbit. R35 berupa abstrak konferensi. Tahun mengikuti terbitan yang teridentifikasi atau unggahan awal arXiv. Entri arXiv tidak otomatis menandakan penelaahan sejawat. Ini kajian terarah tanpa klaim cakupan sistematis. [Bibliografi BibTeX](./REFERENCES.bib) menggunakan nomor yang sama dengan matriks. Nomor tersebut khusus seri R dan terpisah dari nomor sumber dalam PDF rencana awal.

## Apa yang mengubah rancangan

- **Waktu lebih penting daripada akurasi klip.** R01 dan R05 memisahkan persoalan mengenali bunyi, menentukan arah, dan menunggu data terkumpul. Laporan perlu mencatat waktu keluaran, termasuk waktu menunggu jendela audio.
- **Satu lokasi bisa menipu.** Perubahan pantulan di R01 dan respons bodi di R03 dapat menggeser prediksi. Pisahkan sesi, lakukan kalibrasi ulang dan uji lokasi lain bila tersedia.
- **Suara keras bukan ukuran jarak.** R02 masih menunjukkan kesulitan lokalisasi metrik. R34 menemukan suara kendaraan roda dua listrik lebih lemah pada laju rendah. Kamera harus tetap bekerja sendiri.
- **Keterangan waktu dari luar mobil penting.** R21 menunjukkan manfaat belajar dari video. Dalam skenario tertutup, memakai video mobil sebagai satu-satunya acuan akan menghapus interval yang justru ingin kita ukur.
- **Uji motor lokal perlu menahan faktor pengganggu.** R31 memakai peta HD, R32 menguji variasi jarak, R33 dan R35 mengklasifikasi knalpot. Membandingkan unit A dan B menguji perpindahan antarunit. Untuk mengisolasi knalpot diperlukan mesin yang sama dan perlakuan terkontrol terpisah.

## Sepuluh bacaan inti

### R01 · [Hearing What You Cannot See: Acoustic Vehicle Detection Around Corners](https://arxiv.org/abs/2007.15739)

Yannick Schulz dkk. (2021) · § IV, Tabel IV dan § G

Tikungan tertutup, Prius dengan 56 MEMS sinkron 48 kHz. Klasifikasi arah dari pantulan. Saat diam, akurasi 0,92 dan keunggulan waktu lebih dari 1 detik terhadap Faster R-CNN. Tabel IV menunjukkan akurasi 0,53 dan 0,56 untuk dua arah transfer dinamis lintas lingkungan. Geometri lokasi berpengaruh.

**Untuk uji kita** — Pisahkan hari dan lokasi. Bagian G melaporkan subset terbaik tujuh kanal mendekati 56 pada data statis. Uji dua dan enam pada rekaman identik.

### R02 · [AcousticBEV: Acoustic BEV Object Localization for Intelligent Vehicles](https://arxiv.org/abs/2611.19381)

Ziang Liu dkk. (2026) · Tabel II dan pembagian data

AcousticScenes, 32 mikrofon dan anotasi LiDAR. Prediksi pusat objek tanpa kelas, dikondisikan oleh laju mobil. Tabel II memberi F1 47,7% dan 45,1% pada toleransi 5° dan 5 m. Set uji 732 sampel dari 24 adegan. Kategori sulit mencakup dua atau tiga kendaraan. F1 posisi tidak mengukur deteksi tepat waktu.

**Untuk uji kita** — Jangan menjanjikan jarak. Ukur sisi dan waktu terhadap bumper. Pisahkan sesi karena sampel satu adegan berkorelasi.

### R03 · [Hearing the Vehicle's Shadow: Vehicle-Related Transfer Functions for Acoustic Digital Twins](https://arxiv.org/abs/2612.26433)

Seegert & Betz (2026) · Respons dan validasi pengukuran

Pengukuran respons bodi dengan impuls dan pengeras suara. Model VRTF menurunkan galat level simulasi pada mikrofon terhalang di atas 1 kHz dari 20–27 dB ke sekitar 5 dB. Saat kendaraan melintas lebih dari 8 m, bayangan akustik terukur lebih lemah dari prediksi. Angka itu galat model, bukan gain deteksi.

**Untuk uji kita** — Kalibrasi setelah pemasangan. Ukur respons dekat dan jauh, kedua sisi. Jangan menyamakan semua level tanpa mengecek efek bodi.

### R04 · [Spatio-Temporal Calibration of a Vehicle-Mounted Microphone Array for Autonomous Driving](https://arxiv.org/abs/2611.14003)

Marvin Seegert dkk. (2026) · Kalibrasi dan validasi

Delapan mikrofon sepanjang 4,9 m pada satu mobil. Impuls tersebar mengestimasi posisi dan offset waktu. Residu jarak kalibrasi pada titik terpisah 6,37 cm dengan batas derau 6,07 cm. Residu kalibrasi tidak sama dengan kesalahan posisi kendaraan bergerak. Delapan kanal berbeda dari susunan kita.

**Untuk uji kita** — Gunakan titik impuls yang tersebar. Uji ulang dengan titik yang tidak dipakai saat kalibrasi. Catat perubahan posisi sesudah dudukan dipasang ulang.

### R05 · [Emergency Vehicles Audio Detection and Localization in Autonomous Driving](https://arxiv.org/abs/2109.14797)

Hongyi Sun dkk. (2021) · § II dan data eksperimen

Sirene, 20 jam positif dan 10 jam negatif. Dua perangkat masing-masing empat kanal. Bagian II memakai cuplikan 1,5 detik pada 48 kHz. Median galat sudut 9,64° pada rentang 10–50 m. Sirene lebih khas daripada bunyi mesin. Waktu inferensi di bawah 50 ms tidak mencakup seluruh durasi pengamatan.

**Untuk uji kita** — Catat waktu keluaran sejak rekaman mulai. Jangan menghitung latensi model sebagai keseluruhan waktu respons.

### R08 · [IDMT-Traffic: An Open Benchmark Dataset for Acoustic Traffic Monitoring Research](https://arxiv.org/abs/2104.13620)

Jakob Abeßer dkk. (2021) · § III–IV

IDMT-Traffic, pasangan stereo sE8 dan MEMS berjarak 18,5 cm. Ada 4.718 kejadian dalam sekitar 2,5 jam. Hanya 251 motor, sedangkan mobil 3.903. Evaluasi artikel memakai sE8. Sekitar 5,3% peristiwa merupakan motor. Geometri perekaman tepi jalan dan hasil sE8 tidak mewakili mikrofon pada mobil.

**Untuk uji kita** — Pakai untuk menguji pembaca berkas atau pralatih. Laporkan hasil motor terpisah. Uji akhir harus dari mobil sendiri.

### R16 · [Multi-ACCDOA: Localizing and Detecting Overlapping Sounds from the Same Class with Auxiliary Duplicating Permutation Invariant Training](https://arxiv.org/abs/2110.07124)

Kazuki Shimada dkk. (2021) · DCASE 2021 dan pengaturan eksperimen

DCASE 2021 Task 3, 600 adegan berdurasi semenit. Multi-ACCDOA dan ADPIT memberi beberapa keluaran untuk kejadian berkelas sama. Pembagian data 400, 100, 100. Dua belas kelas dengan respons impuls dalam ruang. Tidak mengandung bukti langsung untuk motor menyelip.

**Untuk uji kita** — Untuk dua motor, beri label kiri dan kanan secara independen. Uji kasus dua sumber di sisi yang sama secara terpisah.

### R23 · [Exploring Audio-Visual Information Fusion for Sound Event Localization and Detection In Low-Resource Realistic Scenarios](https://arxiv.org/abs/2406.15160)

Ya Jiang dkk. (2024) · Set STARSS23 dan eksperimen

STARSS23, 13 kelas, sekitar 3,83 jam latih dan 3,22 jam uji pengembangan. Jiang dkk. menguji ResNet-Conformer, augmentasi serta integrasi audio-visual di DCASE 2023. Metrik SELD pada lingkungan tersebut tidak menjawab nilai waktu tambahan bagi pengemudi. Sampel berurutan berkorelasi.

**Untuk uji kita** — Bandingkan fusi sederhana dengan cabang tunggal dan pisahkan sesi sebelum membuat potongan audio.

### R28 · [BEVFusion: Multi-Task Multi-Sensor Fusion with Unified Bird's-Eye View Representation](https://arxiv.org/abs/2205.13542)

Zhijian Liu dkk. (2022) · Tabel I

nuScenes, Tabel I pada set uji. BEVFormer kamera 44,5 mAP, CenterPoint LiDAR 60,3 dan BEVFusion gabungan 70,2. Selisih terhadap CenterPoint 9,9 poin. Model, data masukan dan biaya komputasi berbeda. Tidak ada cabang audio dalam tabel ini.

**Untuk uji kita** — Jaga agar detektor visual dan ambang evaluasi waktu konsisten. Jangan mengutip mAP sebagai peluang motor terdeteksi.

### R30 · [BEVFusion: A Simple and Robust LiDAR-Camera Fusion Framework](https://arxiv.org/abs/2205.13790)

Tingting Liang dkk. (2022) · Eksperimen gangguan LiDAR

nuScenes, cabang kamera dan LiDAR terpisah. Liang dkk. mensimulasikan kegagalan dengan menghapus titik LiDAR dalam kotak objek dengan probabilitas 0,5. Model tetap punya jalur visual mandiri. Penghapusan sintetis tidak meniru semua gangguan fisik. Makalah BEVFusion ini berbeda dari karya Liu pada R28.

**Untuk uji kita** — Putuskan kanal audio saat uji rekaman ulang. Kamera harus tetap bisa mendeteksi motor senyap.

## Rujukan langsung untuk motor dan kontrol pembanding

**R27 · [Motorcycle detection and classification in urban Scenarios using a model based on Faster R-CNN](https://arxiv.org/abs/1808.02299)** — Motor perkotaan, kamera bergerak. Faster R-CNN mencapai AP 75% pada data dengan banyak oklusi dan hingga 92% di data oklusi rendah. Dataset juga berbeda dalam sudut dan latar. Selisih bukan efek kausal oklusi murni. Ulangi lintasan yang sama dengan posisi penghalang berbeda.

**R31 · [Adding ears to intelligent connected vehicles by combining microphone arrays and high definition map](https://doi.org/10.1049/itr2.12091)** — Enam mikrofon atap dan peta HD. Jiang dkk. menguji lokalisasi kendaraan yang melintas dan menyalip dengan bantuan peta. Informasi lajur dari peta membantu membatasi kandidat lokasi. Uji tiga per sisi tanpa peta dan laporkan hanya sisi.

**R32 · [ASEAN NCAP’s Study on the Effectiveness of Passenger Car Blind Spot Technology (BST) to Detect Motorcycles](https://jsaem.my/index.php/journal/article/view/113)** — Uji ASEAN NCAP di Putrajaya, delapan mobil dan enam motor. Kinerja blind spot berbeda antar mobil dan jarak kendaraan penting dalam evaluasi. Kondisi lintasan Malaysia belum mewakili seluruh arus campuran Indonesia. Catat celah samping serta laju relatif. Bandingkan dengan blind spot bawaan bila tersedia.

**R33 · [Automatic Classification of Motorcycle Exhaust Noise with MFCC and CNN for Urban Noise Monitoring](https://doi.org/10.1109/TSSA68467.2025.11303828)** — Suara knalpot, 598 sampel termasuk 61 rekaman primer. MFCC dan CNN mengklasifikasi kebisingan. F1 kelas bising 0,82 pada konfigurasi terbaik. Rekaman primer stasioner dengan gas tetap atau langsam. Kelas bising bukan posisi motor. Pakai MFCC sebagai pembanding. Tambahkan motor diam yang digeber sebagai kontrol negatif.

**R34 · [Acoustic Directivity and Detectability of Electric Powered Two-Wheelers](https://doi.org/10.3813/AAA.919131)** — Lima motor kecil dan uji dengar pada 37 orang. Motor listrik pada kecepatan rendah lebih senyap. Uji dengar melibatkan pendekatan 20 km/jam. Respons pendengar manusia tidak mengukur kinerja mikrofon otomatis. Masukkan unit senyap dan pertahankan jalur visual mandiri.

**R35 · [Motorcycles Exhaust Recognition based on Acoustic Signal using Time-Domain Audio Features](https://upiconf.org/2020/aasec/kfz/abstract/vuC8dLAq2)** — Abstrak konferensi UNJ tentang suara knalpot. Fitur domain waktu dan jaringan saraf membedakan knalpot racing dan standar. Abstrak belum memberi dasar generalisasi lintas motor dan jarak. Pisahkan identitas motor dari tipe knalpot. Jangan menyimpulkan efek knalpot dari dua motor berbeda.

## Konteks di luar korpus

- [Ford US9598076B1](https://patents.google.com/patent/US9598076B1/en) — Deteksi motor menyelip melalui fitur visual dan audio. Dokumen teknis terdahulu. Tidak memberikan validasi lokal.

- [US20260240276A1](https://patents.google.com/patent/US20260240276A1/en) — Array mikrofon pada helm untuk mendeteksi mesin di titik buta. Pemasangan sensor pada helm berbeda dari tepi atap mobil.

- [BPS, data tahun 2024](https://www.bps.go.id/id/statistics-table/2/NTcjMg%3D%3D/jumlah-kendaraan-motor.html) — Populasi 139.450.013 sepeda motor. Angka kendaraan terdaftar tidak mengukur frekuensi konflik.

- [TU Delft, OVAD](https://research.tudelft.nl/en/datasets/ovad-occluded-vehicle-acoustic-detection-dataset/) — Data uji pembacaan rekaman multikanal. Lokasi tikungan dan array berbeda.

- [Tesla Vision](https://www.tesla.com/en_gb/support/autopilot) — Model 3/Y di pasar tertentu berbasis kamera. Bukan sumber skor prototipe.

- [Waymo generasi 6](https://waymo.com/blog/2024/08/meet-the-6th-generation-waymo-driver/) — Kamera, radar, LiDAR dan audio eksternal. Fungsi spesifik deteksi motor tidak dapat diasumsikan.

Lanjut ke [celah penelitian](./RESEARCH_GAP.md), [usulan kontribusi](./NOVELTY.md) dan [protokol uji](./METHODOLOGY.md).
