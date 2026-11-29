## Perbandingan Tiga Kriteria Penentuan k

Ketiga varian memakai himpunan fitur dan penskalaan yang sama, sehingga yang dibandingkan benar-benar kriteria pemilihan k.

| Varian   | Dikerjakan   | Kriteria             | Cara memilih             |   k terpilih |   Silhouette |   Davies-Bouldin |   Inertia |
|:---------|:-------------|:---------------------|:-------------------------|-------------:|-------------:|-----------------:|----------:|
| Varian 1 | Anggota 1    | Metode Elbow         | titik siku kurva inertia |            4 |       0.3519 |           0.9938 |   5398.96 |
| Varian 2 | Anggota 2    | Silhouette Score     | nilai tertinggi          |            3 |       0.3534 |           1.0319 |   7031.65 |
| Varian 3 | Anggota 3    | Davies-Bouldin Index | nilai terendah           |            4 |       0.3519 |           0.9938 |   5398.96 |

**k yang dipakai untuk model final: 4** (2 dari 3 kriteria menunjuk k ini).

> Kolom Inertia tidak dibandingkan antarbaris dengan k berbeda, karena inertia selalu turun ketika k bertambah.
