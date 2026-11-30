# Proyek Akhir Klasterisasi: Segmentasi Pasien pada Stroke Prediction Dataset

Proyek Akhir mata kuliah **Pembelajaran Mesin (INF62325)**, Prodi Informatika, kelas INF 5B.
Dosen pengampu: Ardi Susanto, S.Kom., M.Cs.

## Anggota Kelompok

| Nama | Varian yang dikerjakan |
|---|---|
| Istafty Keva Yuftika | Varian dasar |
| Dewi Ikrimah | Varian parameter (pemilihan K: Silhouette K=2-10 vs Elbow) |
| Muhammad Dhiyaul Haque | Varian fitur |

## Ringkasan

Proyek ini menerapkan **K-Means** untuk mengelompokkan pasien (segmentasi) pada
*Stroke Prediction Dataset* (Kaggle, fedesoriano). Tujuannya menemukan kelompok
pasien dengan profil kesehatan yang mirip, lalu membandingkan hasil klaster dari
beberapa varian eksperimen.

- **Dataset:** 5.110 baris, 12 kolom; kolom `bmi` memiliki 201 nilai kosong.
- **Metode:** K-Means Clustering.
- **Evaluasi:** Silhouette Score dan metode Elbow.

## Struktur Folder

```
proyek-akhir-klastering/
├── README.md                          <- pernyataan urutan kerja (sel 1.9)
├── EDA_Stroke_Prediction.ipynb        <- notebook utama (Tahap 1: EDA, dilanjutkan klasterisasi)
└── healthcare-dataset-stroke-data.csv <- dataset
```

## Pernyataan Urutan Kerja (Sel 1.9)

Pekerjaan pada notebook dilakukan dengan urutan berikut, dari atas ke bawah,
dan setiap tahap memakai keluaran tahap sebelumnya:

1. **Memuat data.** Dataset dibaca dan diperiksa bentuknya (5.110 baris, 12 kolom).
2. **EDA (Tahap 1).** Memeriksa tipe data, statistik deskriptif, nilai kosong
   (`bmi`: 201 baris), distribusi tiap fitur, pencilan, dan korelasi antar fitur.
3. **Pembersihan data.** Menangani nilai kosong `bmi` dan menghapus kolom
   identitas (`id`) yang tidak bermakna untuk klasterisasi.
4. **Pemilihan fitur.**
   - **Himpunan A (model utama):** 3 fitur numerik kontinu, yaitu `age`,
     `avg_glucose_level`, dan `bmi`.
   - **Himpunan B (pembanding):** 5 fitur kesehatan, yaitu Himpunan A
     ditambah `hypertension` dan `heart_disease`.
5. **Penskalaan fitur.** Fitur distandarkan sebelum K-Means karena algoritma ini
   berbasis jarak dan peka terhadap perbedaan skala.
6. **Penentuan jumlah klaster (K).** Silhouette Score untuk K=2 sampai 10
   dibandingkan dengan metode Elbow, lalu K dipilih dari hasil keduanya.
7. **Pelatihan K-Means.** Model dilatih dengan K terpilih pada Himpunan A,
   kemudian pada Himpunan B sebagai pembanding.
8. **Evaluasi dan interpretasi.** Kualitas klaster dinilai dengan Silhouette
   Score, lalu tiap klaster diprofilkan (rata-rata fitur per klaster) untuk
   dibaca sebagai segmen pasien.

Label stroke (`stroke`) tidak dipakai sebagai masukan klasterisasi; kolom ini
hanya dipakai setelah klaster terbentuk, untuk melihat sebaran kasus stroke
pada tiap klaster.

## Cara Menjalankan

1. Letakkan `healthcare-dataset-stroke-data.csv` di folder yang sama dengan notebook.
2. Buka `EDA_Stroke_Prediction.ipynb` di Jupyter atau Google Colab.
3. Jalankan seluruh sel secara berurutan (*Run All*).

Pustaka yang digunakan: `pandas`, `numpy`, `matplotlib`, `seaborn`, `scikit-learn`.
