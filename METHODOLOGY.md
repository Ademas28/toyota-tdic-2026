# Protokol eksperimen · Suara Samping

**Versi 1 · Desember 2026 · Usulan, belum diuji di lapangan**

[Landasan](./LITERATURE_REVIEW.md) · [Kalkulator dan lembar hasil](./Kalkulator-Uji-Motor-TDIC.xlsx) · [Diagram awal](./Rencana-Uji-Motor-TDIC.pdf)

## 1. Putuskan apakah eksperimen perlu dilanjutkan

Februari 2027. Pinjam dua kamera dan perekam audio. Jalankan 8–12 percobaan pendahuluan yang mencakup sisi kiri dan kanan, kondisi bebas dan terhalang. Pisahkan dari set evaluasi. Pastikan kamera mencakup kedua lintasan secara wajar. Catat waktu bunyi pertama, penampakan visual pertama, dan deteksi visual pertama. Cari lintasan yang secara alami terlambat dideteksi. Jika semuanya tepat waktu, tinjau ulang masalah sebelum membeli perangkat.

Uji hanya di lintasan tertutup dengan pengawas, pengendara terlatih dan persetujuan pemilik kendaraan. Tentukan jarak aman, ruang berhenti, pengaman kabel, batas laju dan kondisi penghentian bersama pengelola lintasan. Letakkan penghalang statis di luar lintasan. Hentikan jika ada orang memasuki jalur, dudukan bergeser atau pandangan pengendara terganggu. Alarm hanya direkam untuk pemutaran ulang. Jangan kirim perintah ke pengendara, rem, atau kemudi.

## 2. Kalibrasi dan acuan

Maret 2027. Pasang L1, L2, L3 dari depan ke belakang di sisi kiri menurut arah maju mobil, R1–R3 di kanan. Catat koordinat kapsul dalam meter dengan acuan tengah bumper belakang. Gunakan antarmuka audio dengan clock bersama, enam kanal PCM 48 kHz, gain tetap, pelindung angin dan penahan getaran. Uji kecukupan daya, clipping, urutan kanal serta dua aliran video sebelum sesi.

- Rekam pulsa yang terlihat dan terdengar pada awal dan akhir sesi. Ukur offset antarvideo dan audio, koreksi waktu tempuh bunyi dari posisi penanda serta pergeseran waktu secara linear. Bila sisa galat sinkronisasi melebihi satu frame video acuan, ulangi atau tandai sesi tidak sah sebelum melihat hasil model. Simpan galat dalam milidetik.
- Sebarkan sumber uji di kedua sisi pada beberapa posisi dekat dan jauh. Simpan posisi terpisah untuk validasi. Bandingkan gain dan waktu tiba saat terpasang. Bodi dapat mengubah lintasan bunyi [R03–R04]. Jika jarak kapsul 1,8 m, batas jalur langsung sekitar 252 sampel di 48 kHz pada 343 m/s. Hitung ulang per pasangan dan suhu setempat.
- Dua kamera pada mobil menghadap serong ke belakang. Kamera acuan terpisah dan lebih tinggi harus melihat motor sebelum, selama, dan sesudah oklusi. Penanda di tanah sejajar bumper belakang. Acuan waktu adalah roda depan memotong garis, bukan waktu tabrakan.
- Beri setiap berkas ID anonim. Simpan audio dan wajah secara terbatas dengan persetujuan peserta. Samarkan wajah, pelat serta percakapan sebelum berbagi rekaman. Simpan anotasi terpisah dari data mentah.

## 3. Desain lapangan

April 2027. Mobil diam, mesin menyala. Dua unit motor × dua sisi × dua laju relatif (10 dan 20 km/jam) × dua kondisi pandangan × sepuluh ulangan = 160 lintasan. Lakukan dalam blok sesi berbeda dan acak urutan kondisi dalam batas operasional lintasan. Catat laju aktual menggunakan dua penanda berjarak diketahui, celah samping, arah angin, gas, tipe mesin, knalpot, gangguan, dan identitas sesi. Untuk kondisi terhalang, dokumentasikan bagian lintasan yang benar-benar tidak terlihat. Tandai ulang kondisi yang gagal sejak pemeriksaan acuan, sebelum menghitung prediksi.

Rekam kontrol negatif untuk pelatihan dan validasi, **ditambah minimal tiga jam khusus uji** berisi mobil, klakson, motor diam digeber, menjauh, dan lewat di jalur lain. Jangan memakai rekaman uji untuk memilih ambang. Usahakan kondisi latar negatif setara antarunit dan bebas cuplikan dari unit uji dalam latih.

**Kolom log mentah** — ID, sesi, unit, sisi, laju, jarak samping, kondisi, waktu terlihat, waktu garis, sistem, waktu alarm, sisi prediksi, skor, kualitas audio, status visual, dan alasan gagal. Catat semua alarm, termasuk salah sisi. Sisihkan dua penilai untuk memeriksa ulang kasus ambigu tanpa melihat prediksi. Simpan waktu absolut agar perhitungan dapat diulang. Excel menerima hasil ringkasnya.

## 4. Model yang akan dibandingkan

Mei 2027. Parameter berikut adalah titik awal yang bisa diuji pada set validasi. Pakai jendela kausal yang hanya berisi data hingga saat prediksi.

1. **Kamera** — detektor objek pralatih dengan kelas sepeda motor dan pelacak sederhana. Kunci versi, bobot, resolusi, area pengamatan dan perangkat. Tentukan sisi dari lintasan visual pada bidang yang dikalibrasi. Pakai cabang visual yang sama untuk semua konfigurasi.
2. **Audio enam kanal** — hitung MFCC, rata-rata serta simpangan baku per jendela 250 ms dengan langkah 50 ms. Latih SVM untuk bunyi motor mendekat versus pengganggu. Pasang normalisasi pada data latih saja. Periksa baseline energi kiri–kanan dan bandingkan dengan GCC-PHAT. Untuk enam kanal, jumlahkan kecocokan jeda pada kandidat posisi tiap sektor dengan SRP-PHAT [R11]. Enam kanal memberi 15 pasangan, dua kanal hanya satu. L3–R3 hanya menilai kecenderungan sisi.
3. **Kamera + L3/R3** dan **kamera + enam kanal** — latih ulang cabang audio dengan kanal yang tersedia. Jika skor motor melewati ambang, tidak clipping, margin antarsisi cukup, dan tiga jendela berturut-turut sepakat, keluarkan dugaan sisi. Jeda konsistensi menambah sedikitnya 100 ms setelah jendela pertama. Catat waktu keluaran saat syarat terpenuhi tanpa memundurkan stempel waktu. Jika arah ambigu, tahan dugaan audio. Kamera dapat tetap memberi peringatan sendiri.
4. **Uji tambahan** — ulangi tanpa syarat konsistensi, matikan audio, dan simulasikan gangguan satu kanal. Catat perbedaan ini di log terpisah. Bila kamera dan audio berlawanan, simpan dua peristiwa beserta status konflik. Jangan hapus salah sisi setelah konfirmasi. Bila tersedia, rekam indikator blind spot bawaan sebagai pembanding tersendiri.

Latih A dan uji B, lalu tukar. Sisihkan sesi validasi dari unit latih. Pisahkan hari pengujian, seluruh lintasan dan rekaman negatif sebelum memotong jendela. Tentukan prosedur dan fitur sebelum membuka kedua set uji. Pilih ambang tiap sistem pada validasi untuk memaksimalkan keberhasilan tepat waktu dengan batas alarm sama. Jika tidak ada ambang yang memenuhi, laporkan kegagalan. Pertahankan ambang pada uji. Setiap lintasan hanya menyumbang satu prediksi di luar pelatihan per sistem.

## 5. Ukuran keberhasilan dan aturan keputusan

Juni 2027. Jendela evaluasi berlangsung dari tiga detik sebelum garis hingga saat melintas. Hitung selisih waktu garis dikurangi keluaran sisi benar pertama. Waktu keluaran sudah memuat latensi. Jangan kurangi dua kali. Isikan detik 0–3 di tab **Lintasan**. Masukkan X jika tidak ada sisi benar dalam jendela. Kosong berarti belum diuji. Catat salah sisi bahkan jika diikuti koreksi.

- **Utama** — bandingkan kamera + enam kanal dengan kamera pada 80 lintasan tertutup. Sukses jika sisi benar setidaknya 0,5 detik sebelum garis. Delta poin = 100 × (jumlah hanya gabungan sukses − jumlah hanya kamera sukses) / 80. Laporkan juga sel keduanya sukses dan keduanya gagal.
- **Sekunder** — dua versus enam kanal, audio sendiri, kondisi terbuka, unit, sisi, laju, salah sisi dan abstensi. Ringkas median keunggulan waktu hanya untuk pasangan yang sama-sama mengeluarkan sisi benar, sertakan jumlah pasangannya. Laporkan waktu dugaan dan waktu konfirmasi secara terpisah.
- **Alarm palsu** — gabungkan alarm berulang di sisi sama dengan sela di bawah satu detik. Bagi peristiwa pada kontrol negatif dengan durasi jam kontrol. Laporkan salah sisi pada lintasan positif secara terpisah agar penyebut jam tetap sah. Hitung kurva keberhasilan terhadap alarm per jam karena batas yang sama belum menjamin laju aktual identik.
- **Ketidakpastian** — lakukan bootstrap berpasangan per blok sesi, 2.000 ulangan, batasi pada kondisi yang dinilai, tampilkan persentil 2,5 dan 97,5. Jika sesi independen terlalu sedikit, tampilkan hitungan mentah per sesi dan hindari klaim generalisasi. Bahkan nol alarm selama tiga jam masih memberi batas atas Poisson satu sisi 95% sekitar −ln(0,05)/3 = 1,00 per jam bila dianggap stasioner. Perpanjang uji sebelum keputusan produk.
- **Lanjut** bila kenaikan minimal 10 poin (delapan lintasan bersih) dengan maksimal satu alarm palsu per jam pada tiap varian yang dibandingkan. Periksa penurunan pada kondisi terbuka dan konsistensi antarunit. Jika interval masih lebar, ulangi pengambilan data. Hasil serupa dua dan enam kanal hanya mendukung penyederhanaan sementara, belum membuktikan ekuivalensi statistik.

Uji batas terpisah mencakup motor ketiga yang senyap, mobil bergerak pelan dan dua motor bersamaan. Ubah satu faktor per percobaan. Untuk dua motor, beri label per sisi dan akui bila jumlah sumber pada sisi sama tidak dapat diestimasi. Target ini merupakan seleksi prototipe. Tidak ada kesimpulan sertifikasi, pengurangan kecelakaan atau kemampuan melaju otonom.
