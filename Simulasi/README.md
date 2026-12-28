# Uji arah suara dengan dua sumber sintetis

Tujuan pemeriksaan ini adalah mencari kondisi ketika arah sumber dominan berbeda dari arah sasaran. Grafik pada slide 8 merangkum [300 baris hasil](./hasil_sintetis.csv). Tidak ada masukan kamera, bunyi motor, model terlatih, atau data dari lintasan fisik.

## Menjalankan ulang

Dari folder utama proyek, jalankan perintah berikut dengan Python 3.10 atau lebih baru dan NumPy. Skrip [cek_arah.py](./cek_arah.py) akan memperbarui CSV di folder ini.

```powershell
python Simulasi/cek_arah.py
```

## Apa yang dihitung

1. Posisi mikrofon memiliki koordinat melintang ±0,9 m dan memanjang 3,6 m, 1,8 m dan 0 m dari tengah bumper belakang. Nilai ini asumsi geometris.
2. Dua sumber dibuat dengan derau acak independen pada 120–4.000 Hz. Sinyal sepanjang 250 ms direkam secara virtual pada 48 kHz dengan kecepatan rambat 343 m/s. Perambatan memakai pergeseran fase di domain frekuensi pada blok periodik dan pelemahan amplitudo berbanding terbalik dengan jarak. Ada tambahan derau kanal independen kecil.
3. Sasaran di kiri atau kanan pada jarak lateral 2,2 m dan jarak longitudinal 3, 7 atau 12 m. Pengganggu ada di sisi seberang pada jarak lateral 2,2 m dan longitudinal 14 m. Pengali 0, 1, 2, 4 dan 8 berlaku pada amplitudo sumber sebelum peredaman jarak. Setiap geometri memakai sepuluh realisasi acak. Sinyal dasar sama antartingkat untuk menjaga perbandingan berpasangan.
4. GCC-PHAT menghitung korelasi pasangan. SRP-PHAT menjumlahkannya pada titik kandidat dan memilih sisi dengan nilai maksimum. Pasangan L3–R3 dibandingkan dengan seluruh 15 pasangan. Kode memeriksa kasus hening, kasus tanpa pengganggu dan tiga contoh latensi.

| Amplitudo relatif pengganggu | Dua kanal benar dari 60 | Enam kanal benar dari 60 |
|---|---:|---:|
| Tanpa pengganggu | 60 | 60 |
| 1× | 60 | 60 |
| 2× | 24 | 20 |
| 4× | 3 | 0 |
| 8× | 0 | 0 |

## Batas interpretasi

Label “benar” berarti memilih sisi sumber yang lebih dekat. Jika yang dipilih pengganggu, algoritma mungkin melokalisasi sumber lain secara tepat tetapi memilih objek yang salah. Pemilihan satu puncak tidak bisa memutuskan sendiri sumber mana yang relevan bagi pengemudi. Hasil ini belum cukup untuk menyatakan dua mikrofon lebih baik.

Simulasi tidak memasukkan spektrum mesin, bodi mobil, pantulan, angin, perubahan posisi, Doppler atau kualitas mikrofon. Tidak ada prediksi waktu deteksi dari algoritma ini. Perhitungan latensi di fungsi timing merupakan simulasi aritmetika terpisah dengan jarak pemicu asumsi 10 dan 7 m. Jangan campur baris CSV ini dengan 160 lintasan utama pada Excel.

Langkah verifikasi lapangan adalah menguji motor dekat yang senyap dan sumber jauh yang lebih keras, disertai kamera acuan. Catat apakah peringatan mengarah ke motor yang benar serta waktu kesalahan. Lihat [protokol](../METHODOLOGY.md).
