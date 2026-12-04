# Proyek Akhir Klasterisasi: Segmentasi Pasien pada Stroke Prediction Dataset

Proyek Akhir mata kuliah Pembelajaran Mesin, Program Studi Informatika, Kelas 5B. Universitas Islam Negeri Siber Syekh Nurjati Cirebon. Dosen pengampu: Ardi Susanto, S.Kom., M.Cs.

## Aplikasi Web

**Coba aplikasinya: https://kmeans-stroke-prediction.streamlit.app/**

Aplikasi dapat dibuka siapa saja tanpa akun. Pengguna mengisi tiga nilai untuk **satu** pasien (usia, kadar glukosa rata-rata, dan BMI), lalu menekan tombol **Tentukan segmen**. Aplikasi menampilkan nama segmen, ciri khasnya, posisi nilai yang diisi terhadap rata-rata seluruh pasien, dan saran tindakan pada tingkat segmen.

Cara kerja aplikasi:

- Model, scaler, dan urutan fitur dibaca dari folder `model/` (`model.pkl`, `scaler.pkl`, `fitur.pkl`). Aplikasi **tidak melatih ulang** model.
- Nilai masukan diskalakan dengan `scaler.transform()` (bukan `fit_transform`), dan urutan kolom diambil dari `fitur.pkl`.
- Nama segmen, label isian, satuan, dan saran tindakan dibaca dari `model/segmen.json`.
- Nilai masukan di luar rentang data pelatihan dipotong ke batas pelatihan (pencilan pada data pelatihan juga dibatasi dengan IQR), dan pengguna diberi tahu.

> Hasil aplikasi bukan diagnosis, bukan prediksi penyakit, dan bukan pengganti pemeriksaan tenaga kesehatan.

## Anggota Kelompok

| Nama | NIM | Bagian | Yang dikerjakan |
|---|---|---|---|
| Istafty Keva Yuftika | 2488010007 | Varian 1 | Penentuan k dengan Metode Elbow untuk k = 2 sampai 10 |
| Dewi Ikrimah | 2488010049 | Varian 2 | Validasi k dengan Silhouette Score untuk k = 2 sampai 10 |
| Muhammad Dhiyaul Haque | 2488010041 | Varian 3 | Pemilihan fitur: membandingkan Himpunan A dan B dengan Davies-Bouldin, Calinski-Harabasz untuk k = 2 sampai 10 |

Perbandingan tiga kriteria, pemilihan himpunan fitur final, model final, dan aplikasi web dikerjakan bersama oleh kelompok (Bagian 5 sampai 7).

## Ringkasan

Proyek ini menerapkan K-Means untuk mengelompokkan pasien pada Stroke Prediction Dataset (Kaggle, fedesoriano). Satu baris data mewakili satu pasien.

- **Dataset:** 5.110 baris, 12 kolom. Kolom `bmi` memiliki 201 nilai kosong (3,93 persen), dan tidak ada baris duplikat.
- **Metode:** K-Means Clustering dengan StandardScaler, SEED = 42, dan n_init = 20.
- **Evaluasi:** Inertia (Metode Elbow), Silhouette Score, Davies-Bouldin Index, dan Calinski-Harabasz Index untuk k = 2 sampai 10.
- **Pertanyaan analitik:** berapa jumlah kelompok alami pasien berdasarkan usia, kadar glukosa rata-rata, dan indeks massa tubuh (BMI), dan apa ciri-ciri setiap kelompok yang terbentuk?
- **Model final:** k = 4, Himpunan A (3 fitur), Silhouette 0,3519, Davies-Bouldin 0,9938, stabil terhadap pergantian seed (ARI rata-rata 0,999).
- **Aplikasi:** Streamlit, dipublikasikan di Streamlit Community Cloud (lihat bagian Aplikasi Web di atas).

### Dua himpunan fitur yang dibandingkan

| Himpunan | Fitur | Peran |
|---|---|---|
| A | `age`, `avg_glucose_level`, `bmi` (3 fitur kontinu) | Fitur utama |
| B | Himpunan A + `hypertension` + `heart_disease` (5 fitur) | Fitur pembanding |

## Struktur Repositori

```
proyek-akhir-klastering/
├── app.py                             <- baru: aplikasi Streamlit (wajib di akar)
├── requirements.txt                   <- baru: daftar pustaka aplikasi
├── alat.py                            <- fungsi bersama
├── README.md                          <- diperbarui: + URL aplikasi, nama dan tafsiran segmen
├── model/                             <- baru: seluruh folder wajib terunggah
│   ├── model.pkl                      <- model K-Means terlatih
│   ├── scaler.pkl                     <- StandardScaler terlatih
│   ├── fitur.pkl                      <- urutan fitur
│   └── segmen.json                    <- nama segmen, profil, label, satuan, saran tindakan
├── data/
│   ├── raw.csv
│   ├── data_bersih.csv
│   ├── hasil_klaster.csv              <- baru (Bagian 6)
│   ├── contoh_nilai_masukan.csv       <- baru (Bagian 6, untuk menguji form)
│   ├── tabel_perbandingan.md
│   ├── tabel_perbandingan.csv
│   ├── keputusan_k.json
│   ├── pemilihan_fitur.json
│   └── hasil_varian/
│       ├── varian1.json
│       ├── varian2.json
│       └── varian3.json
├── gambar/
│   ├── eda_distribusi.png
│   ├── eda_korelasi.png
│   ├── varian1_elbow.png
│   ├── varian2_silhouette.png
│   ├── varian3_metrik_per_k.png
│   └── pemilihan_fitur.png
├── notebook/
│   ├── 01_penyiapan_data.ipynb
│   ├── 03_varian_1.ipynb
│   ├── 03_varian_2.ipynb
│   ├── 03_varian_3.ipynb
│   ├── 04_perbandingan.ipynb
│   ├── 05_model_final.ipynb           <- baru (Bagian 6)
│   └── 06_aplikasi.ipynb              <- baru (Bagian 7)
└── laporan/
    └── proposal.pdf
```

Fungsi bersama ketiga varian (`alat.py`) ditulis otomatis ke folder kerja oleh sel Persiapan di setiap notebook dan tidak diubah sendiri-sendiri.

## Pernyataan Urutan Kerja

Pada klastering tidak ada pemisahan data latih dan data uji, karena tidak ada label yang diuji. Pekerjaan dilakukan dengan urutan berikut:

1. **Memuat data.** `raw.csv` dibaca dan diperiksa bentuknya (5.110 baris, 12 kolom).
2. **Pembersihan data (sekali atas seluruh data).** Membuang duplikat (tidak ada), memisahkan kolom identitas (`id`) dan label (`stroke`), membuang kolom kategorikal, mengisi 201 nilai kosong `bmi` dengan median, lalu membatasi (bukan membuang) pencilan dengan IQR x 1,5 hanya pada kolom kontinu (`age`, `avg_glucose_level`, `bmi`). Kolom biner (`hypertension`, `heart_disease`) tidak dibatasi, karena pembatasan IQR pada kolom biner yang timpang mengubah seluruh nilai 1 menjadi 0. Hasilnya disimpan sebagai `data_bersih.csv` dan dipakai ketiga varian apa adanya.
3. **Penskalaan.** StandardScaler dipakai pada tiap varian karena K-Means berbasis jarak Euclidean dan peka terhadap perbedaan skala. Rentang fitur sangat berbeda (usia sekitar 0,08 sampai 82, glukosa sekitar 55 sampai 272, BMI sekitar 10 sampai 98).
4. **Tiga varian eksperimen** berjalan di atas data, fitur, penskalaan, dan SEED yang sama. Hanya kriterianya yang berbeda: Elbow (Varian 1), Silhouette (Varian 2), dan Davies-Bouldin beserta Calinski-Harabasz pada kedua himpunan fitur (Varian 3). Ketiga varian menguji k yang sama, yaitu k = 2 sampai 10.
5. **Bagian 5 (kelompok).** Membandingkan ketiga kriteria untuk menetapkan k, lalu membandingkan Himpunan A dan B pada k yang sama untuk memilih himpunan fitur final.
6. **Bagian 6 (kelompok).** Model dilatih ulang pada himpunan fitur final, lalu model, scaler, dan urutan fitur disimpan dengan joblib ke folder `model/`. Pemeriksaan muat ulang memastikan hasil prediksi model yang disimpan sama persis dengan model di memori.
7. **Interpretasi.** Tiap klaster diprofilkan (simpangan rata-rata fitur terhadap rata-rata seluruh data) lalu diberi nama.
8. **Bagian 7 (kelompok).** Aplikasi web dibangun dengan Streamlit di atas ketiga berkas model, diperiksa dengan pemeriksaan otomatis (17 pemeriksaan, 0 gagal), lalu dipublikasikan di Streamlit Community Cloud.

Label `stroke` tidak dipakai sebagai masukan klasterisasi dan disimpan terpisah dari fitur.

## Tabel Perbandingan Tiga Kriteria

Tabel dibangun dari `varian1.json`, `varian2.json`, dan `varian3.json` (disimpan juga di `data/tabel_perbandingan.md` dan `.csv`).

| Varian | Dikerjakan | Kriteria | Cara memilih k | k terpilih | Silhouette | Davies-Bouldin | Inertia |
|---|---|---|---|---|---|---|---|
| Varian 1 | Anggota 1 | Metode Elbow (k = 2 sampai 10) | titik siku kurva inertia | 4 | 0,3519 | 0,9938 | 5.398,96 |
| Varian 2 | Anggota 2 | Silhouette Score (k = 2 sampai 10) | nilai tertinggi | 3 | 0,3534 | 1,0319 | 7.031,65 |
| Varian 3 | Anggota 3 | Davies-Bouldin Index | nilai terendah | 4 | 0,3519 | 0,9938 | 5.398,96 |

Dua dari tiga kriteria menunjuk k = 4. **k yang dipakai untuk model final: 4.** Kolom inertia tidak dibandingkan antarbaris yang nilai k-nya berbeda, karena inertia selalu turun ketika k bertambah.

### Rincian Varian 3: k menurut tiap kriteria pada kedua himpunan

| Himpunan | Davies-Bouldin (terendah) | Calinski-Harabasz (tertinggi) | Silhouette (tertinggi) | Elbow (titik siku) | k terpilih |
|---|---|---|---|---|---|
| A (3 fitur) | 4 | 4 | 3 | 4 | 4 |
| B (5 fitur) | 3 | 6 | 3 | 5 | 3 |

Pada Himpunan A, tiga dari empat kriteria sepakat di k = 4. Pada Himpunan B, kriterianya menyebar (k = 3, 5, dan 6).

## Pemilihan Himpunan Fitur Final

Kedua himpunan dibandingkan pada k yang sama (k = 4). Inertia tidak dibandingkan antarhimpunan karena jumlah dimensinya berbeda.

| Pada k = 4 | Himpunan A (3 fitur) | Himpunan B (5 fitur) |
|---|---|---|
| Silhouette | 0,3519 | 0,3266 |
| Davies-Bouldin | 0,9938 | 1,0180 |
| Calinski-Harabasz | 3.130,73 | 2.386,37 |

Pemeriksaan kembar dan datar tidak membuang fitur apa pun dari Himpunan B (tidak ada pasangan fitur dengan korelasi di atas 0,9, dan semua fitur memiliki simpangan di atas 0,25 SD). **Himpunan final: Himpunan A (`age`, `avg_glucose_level`, `bmi`).**

## Model Final

| Item | Nilai |
|---|---|
| Algoritma | K-Means (scikit-learn 1.6.1) |
| Fitur | `age`, `avg_glucose_level`, `bmi` |
| Jumlah klaster | k = 4 |
| Silhouette | 0,3519 |
| Davies-Bouldin | 0,9938 |
| Stabilitas (ARI antar seed 0, 7, 99, 2026) | rata-rata 0,999 |
| Uji konsistensi berkas yang disimpan | 100% cocok (300 baris pertama) |

## Profil dan Nama Segmen (Himpunan A, k = 4)

Satuan profil: simpangan baku terhadap rata-rata seluruh data (di atas +0,5 jauh lebih tinggi, di bawah -0,5 jauh lebih rendah). Rata-rata seluruh data: usia 43,2 tahun, glukosa 101,0 mg/dL, BMI 28,7 kg/m2.

| Klaster | Jumlah (persen) | age | avg_glucose_level | bmi | Nama segmen |
|---|---|---|---|---|---|
| 0 | 1.710 (33,5) | +0,75 | -0,44 | -0,18 | Usia lanjut dengan glukosa rendah |
| 1 | 1.007 (19,7) | -0,08 | -0,40 | +1,25 | Usia menengah dengan BMI tinggi |
| 2 | 839 (16,4) | +0,69 | +1,87 | +0,49 | Usia lanjut dengan glukosa tinggi |
| 3 | 1.554 (30,4) | -1,14 | -0,27 | -0,87 | Usia muda dengan BMI rendah |

### Tafsiran dan saran tindakan tiap segmen

Rata-rata nilai asli tiap segmen ditampilkan di samping tafsirannya. Perbandingan "tinggi" dan "rendah" selalu terhadap rata-rata data pelatihan, bukan terhadap standar medis.

| Segmen | Rata-rata asli (usia, glukosa, BMI) | Tafsiran | Saran tindakan (ilustratif) |
|---|---|---|---|
| 0 | 60,1 tahun, 86,5 mg/dL, 27,4 kg/m2 | Kelompok terbesar. Usianya di atas rata-rata, glukosanya di bawah rata-rata, dan BMI dekat rata-rata. | Pemeriksaan kesehatan berkala sesuai usia dan pertahankan pola hidup sehat. |
| 1 | 41,4 tahun, 87,5 mg/dL, 37,6 kg/m2 | Usia dekat rata-rata, glukosa di bawah rata-rata, dan BMI jauh di atas rata-rata. Ciri pembedanya adalah BMI. | Anjurkan edukasi pengaturan berat badan dan aktivitas fisik. |
| 2 | 58,9 tahun, 163,0 mg/dL, 32,2 kg/m2 | Kelompok terkecil. Usia dan BMI di atas rata-rata, glukosa jauh di atas rata-rata. Ciri pembedanya adalah glukosa. | Anjurkan pemeriksaan kadar gula darah dan konsultasi ke tenaga kesehatan. |
| 3 | 17,4 tahun, 92,2 mg/dL, 22,5 kg/m2 | Kelompok paling muda dengan BMI terendah. | Edukasi gaya hidup sehat sejak dini. |

Rekomendasi bersifat ilustratif pada tingkat segmen, bukan saran klinis atau penilaian risiko terhadap orang nyata.

## Paragraf Kesimpulan

Model final memakai k = 4. Elbow (Varian 1) dan Davies-Bouldin (Varian 3, nilai 0,9938) menunjuk k = 4, dan Calinski-Harabasz pada Varian 3 juga menunjuk k = 4, sedangkan Silhouette (Varian 2) menunjuk k = 3. Perbedaan ini kecil (Silhouette 0,3534 pada k = 3 dan 0,3519 pada k = 4) dan masuk akal karena tiap kriteria mengukur hal yang berbeda: Elbow menilai penurunan jumlah kuadrat jarak ke pusat klaster, Davies-Bouldin dan Calinski-Harabasz menilai sebaran dalam klaster terhadap jarak antarpusat, sedangkan Silhouette dihitung per titik terhadap klaster tetangga sehingga peka terhadap titik di perbatasan. Data usia, glukosa, dan BMI bersifat kontinu tanpa celah alami, sehingga banyak titik berada di perbatasan (106 baris bernilai Silhouette negatif pada k = 3). Kami memilih k = 4 karena kriteria yang berbasis pusat klaster sepakat dan karena ukuran keempat segmen tidak timpang (16 sampai 34 persen).

Himpunan A (`age`, `avg_glucose_level`, `bmi`) dipakai karena lebih baik daripada Himpunan B pada Silhouette dan Davies-Bouldin di k yang sama, dan karena aplikasi web hanya membutuhkan tiga isian. Pada Himpunan B, klaster terbentuk terutama oleh status penyakit (`hypertension` menyimpang 3,04 SD dan `heart_disease` 4,18 SD), bukan oleh pola usia, glukosa, dan BMI. Silhouette Himpunan B yang tampak tinggi pada k = 3 (0,4896) berasal dari pemisahan oleh kolom biner, sehingga tidak dibandingkan langsung dengan Himpunan A.

Yang dikorbankan: pertama, riwayat hipertensi dan penyakit jantung tidak ikut membentuk segmen, sehingga aplikasi tidak membedakan pasien berdasarkan riwayat penyakit. Kedua, k = 3 dari Silhouette tidak dipakai meskipun nilainya nyaris sama. Ketiga, struktur klaster tergolong lemah tetapi masih dapat dipertanggungjawabkan (Silhouette 0,35; Davies-Bouldin 0,99 pada pita pemisahan sedang), sehingga segmen tidak terpisah tegas. Keempat, pembatasan pencilan dengan IQR x 1,5 menekan 627 nilai glukosa (12,27 persen) ke batas atas 169,36, sehingga pasien dengan glukosa sangat tinggi tidak dibedakan dari yang agak tinggi.

## Keterbatasan dan Catatan Etika

- Dataset tidak mencantumkan satuan. Satuan (usia dalam tahun, glukosa dalam mg/dL, BMI dalam kg/m2) ditetapkan berdasarkan konvensi medis dan dikonfirmasi dari rentang nilai data.
- Data tidak memuat waktu pengukuran atau kejadian stroke, sehingga hasil klaster tidak boleh ditafsirkan sebagai hubungan sebab-akibat.
- Ini data kesehatan yang dipakai hanya untuk latihan metode. Nama segmen dan rekomendasi bukan saran klinis atau penilaian risiko terhadap orang nyata.
- Aplikasi hanya menempatkan satu kasus ke segmen yang pola datanya paling mirip. Hasilnya bukan diagnosis dan bukan prediksi apakah seseorang akan terkena stroke.

## Cara Menjalankan

### Menjalankan notebook

1. Salin folder kerja ke Google Drive (`MyDrive/ProyekML_KlasteringKMeans`) dengan akses Editor untuk semua anggota.
2. Jalankan `01_penyiapan_data.ipynb` sampai selesai untuk menghasilkan `data/data_bersih.csv`.
3. Jalankan `03_varian_1.ipynb`, `03_varian_2.ipynb`, dan `03_varian_3.ipynb`. Ketiganya dapat dikerjakan serentak dan masing-masing menulis `varianN.json`.
4. Jalankan `04_perbandingan.ipynb` setelah ketiga berkas json tersedia.
5. Jalankan `05_model_final.ipynb` (Bagian 6) untuk menghasilkan folder `model/`, lalu `06_aplikasi.ipynb` (Bagian 7) untuk menulis `app.py` dan `requirements.txt`. Jalankan keduanya dalam satu sesi Colab agar versi scikit-learn sama.

### Menjalankan aplikasi di komputer sendiri

Butuh Python 3.12 (disarankan).

```bash
pip install -r requirements.txt
python -m streamlit run app.py
```

Aplikasi terbuka di http://localhost:8501.

### Publikasi di Streamlit Community Cloud

1. Repositori publik, `app.py` di akar, dan folder `model/` ikut terunggah (periksa `.gitignore` agar tidak memblokir `*.pkl`).
2. Buka share.streamlit.io, pilih repositori, branch `main`, dan main file `app.py`.
3. Di **Advanced settings**, pilih **Python 3.12**, lalu Deploy.
4. Versi `scikit-learn` di `requirements.txt` harus sama dengan versi saat model dilatih (1.6.1).

## Pustaka yang Digunakan

pandas, numpy, matplotlib, seaborn, scikit-learn (1.6.1), joblib, streamlit.
