# Proyek Akhir Klasterisasi: Segmentasi Pasien pada Stroke Prediction Dataset

Proyek Akhir mata kuliah **Pembelajaran Mesin (INF62325)**, Program Studi S1 Informatika, Kelas 5B.
Universitas Islam Negeri Siber Syekh Nurjati Cirebon.
Dosen pengampu: Ardi Susanto, S.Kom., M.Cs.

## Anggota Kelompok

| Nama | NIM | Bagian | Yang dikerjakan |
|---|---|---|---|
| Istafty Keva Yuftika | 2488010007 | Anggota 1, Varian 1 | Penentuan k dengan Metode Elbow |
| Dewi Ikrimah | 2488010049 | Anggota 2, Varian 2 | Validasi k dengan Silhouette Score |
| Muhammad Dhiyaul Haque | 2488010041 | Anggota 3, Varian 3 | Pemilihan fitur: membandingkan Himpunan A dan B dengan Davies-Bouldin, Calinski-Harabasz, Silhouette, dan inertia untuk k = 2 sampai 10 |

Perbandingan tiga kriteria dan pemilihan himpunan fitur final dikerjakan bersama oleh kelompok (Bagian 5).

## Ringkasan

Proyek ini menerapkan **K-Means** untuk mengelompokkan pasien pada *Stroke Prediction Dataset*
(Kaggle, fedesoriano). Satu baris data mewakili **satu pasien**.

- **Dataset:** 5.110 baris, 12 kolom. Kolom `bmi` memiliki 201 nilai kosong (3,93 persen), dan tidak ada baris duplikat.
- **Metode:** K-Means Clustering dengan `StandardScaler`, `SEED = 42`, dan `n_init = 20`.
- **Evaluasi:** Inertia (Metode Elbow), Silhouette Score, Davies-Bouldin Index, dan Calinski-Harabasz Index untuk k = 2 sampai 10.
- **Pertanyaan analitik:** berapa jumlah kelompok alami pasien berdasarkan usia, kadar glukosa rata-rata, dan indeks massa tubuh (BMI), dan apa ciri-ciri setiap kelompok yang terbentuk?

**Dua himpunan fitur yang dibandingkan**

| Himpunan | Fitur | Peran |
|---|---|---|
| A | `age`, `avg_glucose_level`, `bmi` (3 fitur kontinu) | Fitur utama |
| B | Himpunan A + `hypertension` + `heart_disease` (5 fitur) | Fitur pembanding |

## Struktur Repositori

```
proyek-akhir-klastering/
├── README.md                          <- baru: + tabel perbandingan & paragraf kesimpulan
├── data/
│   ├── raw.csv
│   ├── data_bersih.csv
│   ├── tabel_perbandingan.md          <- baru (kelompok, Bagian 5)
│   ├── tabel_perbandingan.csv         <- baru (versi terbaca program)
│   ├── keputusan_k.json               <- baru (k yang ditetapkan kelompok)
│   ├── pemilihan_fitur.json           <- baru (himpunan fitur final)
│   └── hasil_varian/
│       ├── varian1.json               <- baru (Anggota 1, Bagian 2)
│       ├── varian2.json               <- baru (Anggota 2, Bagian 3)
│       └── varian3.json               <- baru (Anggota 3, Bagian 4)
├── gambar/
│   ├── eda_distribusi.png
│   ├── eda_korelasi.png
│   ├── varian1_elbow.png              <- baru (Anggota 1)
│   ├── varian2_silhouette.png         <- baru (Anggota 2)
│   ├── varian3_metrik_per_k.png       <- baru (Anggota 3)
│   └── pemilihan_fitur.png            <- baru (kelompok)
├── notebook/
│   ├── 01_penyiapan_data.ipynb
│   ├── 03_varian_1.ipynb              <- baru (Anggota 1)
│   ├── 03_varian_2.ipynb              <- baru (Anggota 2)
│   ├── 03_varian_3.ipynb              <- baru (Anggota 3)
│   └── 04_perbandingan.ipynb          <- baru (kelompok)
└── laporan/
    └── proposal.pdf
```

Fungsi bersama ketiga varian (`alat.py`) ditulis otomatis ke folder kerja oleh sel Persiapan di setiap notebook dan tidak diubah sendiri-sendiri.

## Pernyataan Urutan Kerja

Pada klastering tidak ada pemisahan data latih dan data uji, karena tidak ada label yang diuji. Pekerjaan dilakukan dengan urutan berikut:

1. **Memuat data.** `raw.csv` dibaca dan diperiksa bentuknya (5.110 baris, 12 kolom).
2. **Pembersihan data (sekali atas seluruh data).** Membuang duplikat (tidak ada), memisahkan kolom identitas (`id`) dan label (`stroke`), membuang kolom kategorikal, mengisi 201 nilai kosong `bmi` dengan median, lalu **membatasi** (bukan membuang) pencilan dengan IQR x 1,5 **hanya pada kolom kontinu** (`age`, `avg_glucose_level`, `bmi`). Kolom biner (`hypertension`, `heart_disease`) tidak dibatasi, karena pembatasan IQR pada kolom biner yang timpang mengubah seluruh nilai 1 menjadi 0. Hasilnya disimpan sebagai `data_bersih.csv` dan dipakai ketiga varian apa adanya.
3. **Penskalaan.** `StandardScaler` dipakai pada tiap varian karena K-Means berbasis jarak Euclidean dan peka terhadap perbedaan skala. Rentang fitur sangat berbeda (usia sekitar 0,08 sampai 82, glukosa sekitar 55 sampai 272, BMI sekitar 10 sampai 98).
4. **Tiga varian eksperimen** berjalan di atas data, fitur, penskalaan, dan `SEED` yang sama. Hanya kriterianya yang berbeda: Elbow (Varian 1), Silhouette (Varian 2), dan Davies-Bouldin beserta Calinski-Harabasz pada kedua himpunan fitur (Varian 3).
5. **Bagian 5 (kelompok).** Membandingkan ketiga kriteria untuk menetapkan k, lalu membandingkan Himpunan A dan B pada k yang sama untuk memilih himpunan fitur final.
6. **Interpretasi.** Tiap klaster diprofilkan (simpangan rata-rata fitur terhadap rata-rata seluruh data) lalu diberi nama.

Label `stroke` tidak dipakai sebagai masukan klasterisasi dan disimpan terpisah dari fitur.

## Tabel Perbandingan Tiga Kriteria

Tabel dibangun dari `varian1.json`, `varian2.json`, dan `varian3.json` (disimpan juga di `data/tabel_perbandingan.md` dan `.csv`).

| Varian | Dikerjakan | Kriteria | Cara memilih k | k terpilih | Silhouette | Davies-Bouldin | Inertia |
|---|---|---|---|---|---|---|---|
| Varian 1 | Anggota 1 | Metode Elbow | titik siku kurva inertia | 4 | 0,3519 | 0,9938 | 5.398,96 |
| Varian 2 | Anggota 2 | Silhouette Score | nilai tertinggi | 3 | 0,3534 | 1,0319 | 7.031,65 |
| Varian 3 | Anggota 3 | Davies-Bouldin Index | nilai terendah | 4 | 0,3519 | 0,9938 | 5.398,96 |

Dua dari tiga kriteria menunjuk **k = 4**. **k yang dipakai untuk model final: 4.**
Kolom inertia tidak dibandingkan antarbaris yang nilai k-nya berbeda, karena inertia selalu turun ketika k bertambah.

### Rincian Varian 3: k menurut tiap kriteria pada kedua himpunan

| Himpunan | Davies-Bouldin (terendah) | Calinski-Harabasz (tertinggi) | Silhouette (tertinggi) | Elbow (titik siku) | k terpilih |
|---|---|---|---|---|---|
| A (3 fitur) | 4 | 4 | 3 | 4 | **4** |
| B (5 fitur) | 3 | 6 | 3 | 5 | 3 |

Pada Himpunan A, tiga dari empat kriteria sepakat di k = 4. Pada Himpunan B, kriterianya menyebar (k = 3, 5, dan 6).

## Pemilihan Himpunan Fitur Final

Kedua himpunan dibandingkan pada k yang sama (k = 4). Inertia tidak dibandingkan antarhimpunan karena jumlah dimensinya berbeda.

| Pada k = 4 | Himpunan A (3 fitur) | Himpunan B (5 fitur) |
|---|---|---|
| Silhouette | **0,3519** | 0,3266 |
| Davies-Bouldin | **0,9938** | 1,0180 |
| Calinski-Harabasz | **3.130,73** | 2.386,37 |

Pemeriksaan kembar dan datar tidak membuang fitur apa pun dari Himpunan B (tidak ada pasangan fitur dengan korelasi di atas 0,9, dan semua fitur memiliki simpangan di atas 0,25 SD). **Himpunan final: Himpunan A** (`age`, `avg_glucose_level`, `bmi`).

## Profil dan Nama Segmen (Himpunan A, k = 4)

Satuan profil: simpangan baku terhadap rata-rata seluruh data (di atas +0,5 jauh lebih tinggi, di bawah -0,5 jauh lebih rendah).

| Klaster | Jumlah (persen) | `age` | `avg_glucose_level` | `bmi` | Nama segmen | Rekomendasi tindakan (ilustratif) |
|---|---|---|---|---|---|---|
| 0 | 1.710 (33,5) | +0,75 | -0,44 | -0,18 | Usia Lanjut dengan Glukosa Rendah | Pemeriksaan kesehatan berkala sesuai usia |
| 1 | 1.007 (19,7) | -0,08 | -0,40 | +1,25 | Usia Menengah dengan BMI Tinggi | Edukasi pengaturan berat badan dan aktivitas fisik |
| 2 | 839 (16,4) | +0,69 | +1,87 | +0,49 | Usia Lanjut dengan Glukosa Tinggi | Anjurkan pemeriksaan kadar gula darah dan konsultasi ke tenaga kesehatan |
| 3 | 1.554 (30,4) | -1,14 | -0,27 | -0,87 | Usia Muda dengan BMI Rendah | Edukasi gaya hidup sehat sejak dini |

Rekomendasi bersifat **ilustratif pada tingkat segmen**, bukan saran klinis atau penilaian risiko terhadap orang nyata.

## Paragraf Kesimpulan

Model final memakai **k = 4**. Elbow (Varian 1) dan Davies-Bouldin (Varian 3, nilai 0,9938) menunjuk k = 4, dan Calinski-Harabasz pada Varian 3 juga menunjuk k = 4, sedangkan Silhouette (Varian 2) menunjuk k = 3. Perbedaan ini kecil (Silhouette 0,3534 pada k = 3 dan 0,3519 pada k = 4) dan masuk akal karena tiap kriteria mengukur hal yang berbeda: Elbow menilai penurunan jumlah kuadrat jarak ke pusat klaster, Davies-Bouldin dan Calinski-Harabasz menilai sebaran dalam klaster terhadap jarak antarpusat, sedangkan Silhouette dihitung per titik terhadap klaster tetangga sehingga peka terhadap titik di perbatasan. Data usia, glukosa, dan BMI bersifat kontinu tanpa celah alami, sehingga banyak titik berada di perbatasan (106 baris bernilai Silhouette negatif pada k = 3). Kami memilih k = 4 karena kriteria yang berbasis pusat klaster sepakat dan karena ukuran keempat segmen tidak timpang (16 sampai 34 persen).

**Himpunan A** (`age`, `avg_glucose_level`, `bmi`) dipakai karena lebih baik daripada Himpunan B pada Silhouette dan Davies-Bouldin di k yang sama, dan karena aplikasi web hanya membutuhkan tiga isian. Pada Himpunan B, klaster terbentuk terutama oleh status penyakit (`hypertension` menyimpang 3,04 SD dan `heart_disease` 4,18 SD), bukan oleh pola usia, glukosa, dan BMI. Silhouette Himpunan B yang tampak tinggi pada k = 3 (0,4896) berasal dari pemisahan oleh kolom biner, sehingga tidak dibandingkan langsung dengan Himpunan A.

**Yang dikorbankan:** pertama, riwayat hipertensi dan penyakit jantung tidak ikut membentuk segmen, sehingga aplikasi tidak membedakan pasien berdasarkan riwayat penyakit. Kedua, k = 3 dari Silhouette tidak dipakai meskipun nilainya nyaris sama. Ketiga, struktur klaster tergolong lemah tetapi masih dapat dipertanggungjawabkan (Silhouette 0,35; Davies-Bouldin 0,99 pada pita pemisahan sedang), sehingga segmen tidak terpisah tegas. Keempat, pembatasan pencilan dengan IQR x 1,5 menekan 627 nilai glukosa (12,27 persen) ke batas atas 169,36, sehingga pasien dengan glukosa sangat tinggi tidak dibedakan dari yang agak tinggi.

## Keterbatasan dan Catatan Etika

- Dataset tidak mencantumkan satuan. Satuan (usia dalam tahun, glukosa dalam mg/dL, BMI dalam kg/m2) ditetapkan berdasarkan konvensi medis dan dikonfirmasi dari rentang nilai data.
- Data tidak memuat waktu pengukuran atau kejadian stroke, sehingga hasil klaster tidak boleh ditafsirkan sebagai hubungan sebab-akibat.
- Ini data kesehatan yang dipakai hanya untuk latihan metode. Nama segmen dan rekomendasi bukan saran klinis atau penilaian risiko terhadap orang nyata.

## Cara Menjalankan

1. Salin folder kerja ke Google Drive (`MyDrive/ProyekML_KlasteringKMeans`) dengan akses Editor untuk semua anggota.
2. Jalankan `01_penyiapan_data.ipynb` sampai selesai untuk menghasilkan `data/data_bersih.csv`.
3. Jalankan `03_varian_1.ipynb`, `03_varian_2.ipynb`, dan `03_varian_3.ipynb`. Ketiganya dapat dikerjakan serentak dan masing-masing menulis `varianN.json`.
4. Jalankan `04_perbandingan.ipynb` setelah ketiga berkas json tersedia.

Pustaka yang digunakan: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`, `joblib`.

## Referensi

- Kaggle: Stroke Prediction Dataset (fedesoriano), https://www.kaggle.com/datasets/fedesoriano/stroke-prediction-dataset
- Modul dan panduan Proyek Akhir Pembelajaran Mesin (INF62325), Program Studi S1 Informatika, UIN Siber Syekh Nurjati Cirebon.
