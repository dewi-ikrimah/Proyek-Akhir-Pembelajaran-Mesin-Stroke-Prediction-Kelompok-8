"""
app.py  --  Aplikasi web segmentasi pasien (Tahap 3)
---------------------------------------------------------
Menjalankan di komputer sendiri:
    pip install -r requirements.txt
    streamlit run app.py

Tiga aturan aplikasi yang dipatuhi berkas ini:
  1. Satu kasus, bukan satu berkas. Pengguna mengisi nilai untuk satu baris
     data, lalu menerima satu jawaban. Tidak ada unggahan CSV.
  2. Memberi informasi yang belum diketahui pengguna: segmen mana yang paling
     mirip dengan polanya, dan apa ciri segmen itu.
  3. Memakai scaler yang disimpan, dengan transform. Model tidak dilatih
     ulang di dalam aplikasi.

Tampilan: warna kartu memakai abu-abu transparan dan teks mengikuti tema, sehingga
tampil benar pada mode terang maupun gelap. Mode diganti lewat menu di kanan atas:
Settings -> Theme (Light / Dark / Use system setting).
"""
from __future__ import annotations

import html
import json

import joblib
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Segmentasi Pasien K-Means', page_icon='🩺',
                   layout='wide', initial_sidebar_state='expanded')

# ------------------------------------------------------------------- gaya
CSS = """<style>
.block-container { padding-top: 2.2rem; padding-bottom: 3rem; max-width: 1180px; }

/* ---------- banner utama (gradasi tetap, teks putih: terbaca di kedua mode) */
.hero { background: linear-gradient(120deg, #0f766e 0%, #2563eb 55%, #6d28d9 100%);
  color: #fff; border-radius: 22px; padding: 1.8rem 2.1rem; margin-bottom: 1.3rem;
  box-shadow: 0 12px 32px rgba(37, 99, 235, .28); }
.hero-lencana { display: inline-block; background: rgba(255,255,255,.18);
  border: 1px solid rgba(255,255,255,.38); padding: .15rem .75rem; border-radius: 999px;
  font-size: .78rem; letter-spacing: .02em; margin-bottom: .8rem; }
.hero-judul { font-size: 2rem; font-weight: 800; line-height: 1.15; margin: 0 0 .4rem 0; color: #fff; }
.hero-teks { font-size: 1.02rem; line-height: 1.55; opacity: .94; margin: 0; color: #fff; }

/* ---------- kartu: abu-abu transparan, mengikuti latar tema yang aktif */
.kartu { border: 1px solid rgba(128,128,128,.30); background: rgba(128,128,128,.08);
  border-radius: 18px; padding: 1.05rem 1.25rem; }
.grid { display: grid; gap: .95rem; grid-template-columns: repeat(auto-fit, minmax(230px, 1fr)); }
.grid.segmen { grid-template-columns: repeat(auto-fit, minmax(200px, 1fr)); }
.judul-seksi { font-size: 1.2rem; font-weight: 800; margin: 1.7rem 0 .15rem 0; }
.sub { opacity: .70; font-size: .92rem; margin: 0 0 .85rem 0; }
.redup { opacity: .68; }

/* ---------- hasil utama */
.hasil { border-radius: 22px; padding: 1.35rem 1.6rem; margin: .4rem 0 1rem 0;
  border: 1px solid rgba(128,128,128,.30); border-left: 9px solid var(--w);
  background: rgba(128,128,128,.08);
  background: linear-gradient(135deg, color-mix(in srgb, var(--w) 20%, transparent), rgba(128,128,128,.06)); }
.hasil-label { font-size: .8rem; text-transform: uppercase; letter-spacing: .09em; opacity: .7; }
.hasil-baris { display: flex; flex-wrap: wrap; align-items: center; gap: .8rem; margin: .45rem 0 .9rem 0; }
.hasil-nama { font-size: 1.6rem; font-weight: 800; line-height: 1.2; }
.lencana { display: inline-block; color: #fff; font-weight: 700; font-size: .9rem;
  padding: .28rem .85rem; border-radius: 999px; background: var(--w); }
.lencana.kecil { font-size: .76rem; padding: .16rem .65rem; }
.saran { border-radius: 14px; padding: .8rem 1rem; background: rgba(128,128,128,.13); }
.saran b { display: block; font-size: .8rem; text-transform: uppercase; letter-spacing: .07em; opacity: .75; margin-bottom: .15rem; }
.catatan { font-size: .82rem; opacity: .65; margin-top: .65rem; }

/* ---------- kartu nilai yang diisi */
.metrik-label { font-size: .9rem; opacity: .78; margin-bottom: .2rem; }
.metrik-nilai { font-size: 1.85rem; font-weight: 800; line-height: 1.15; }
.metrik-nilai small { font-size: .9rem; font-weight: 500; opacity: .7; margin-left: .25rem; }
.metrik-pos { font-size: .85rem; margin: .35rem 0 .6rem 0; opacity: .85; }
.metrik-info { font-size: .76rem; opacity: .6; margin-top: .4rem; }

/* ---------- batang simpangan (di kiri rata-rata = biru, di kanan = jingga) */
.track { position: relative; height: 10px; border-radius: 999px; background: rgba(128,128,128,.25); }
.tengah { position: absolute; left: 50%; top: -3px; bottom: -3px; width: 2px; background: rgba(128,128,128,.6); }
.isi { position: absolute; top: 0; bottom: 0; border-radius: 999px; }
.isi.pos { background: linear-gradient(90deg, #f59e0b, #f97316); }
.isi.neg { background: linear-gradient(90deg, #38bdf8, #6366f1); }

/* ---------- daftar ciri */
.ciri { display: grid; grid-template-columns: minmax(96px, 1fr) 3fr 56px; gap: .8rem; align-items: center; padding: .42rem 0; }
.ciri + .ciri { border-top: 1px solid rgba(128,128,128,.18); }
.ciri-z { text-align: right; font-variant-numeric: tabular-nums; font-weight: 700; font-size: .92rem; }
.ciri-judul { font-weight: 700; margin-bottom: .55rem; }

/* ---------- komposisi segmen */
.tumpuk { display: flex; height: 22px; border-radius: 999px; overflow: hidden; background: rgba(128,128,128,.25); }
.tumpuk div { height: 100%; }
.legenda { display: flex; flex-wrap: wrap; gap: .35rem 1rem; margin-top: .75rem; font-size: .86rem; }
.titik { display: inline-block; width: 11px; height: 11px; border-radius: 50%; margin-right: .38rem; }

/* ---------- kartu segmen */
.seg-kartu { border-top: 6px solid var(--w); transition: transform .15s ease, box-shadow .15s ease; }
.seg-kartu.aktif { box-shadow: 0 0 0 2px var(--w), 0 10px 26px rgba(0,0,0,.18);
  background: rgba(128,128,128,.08);
  background: color-mix(in srgb, var(--w) 11%, transparent); }
.seg-atas { display: flex; justify-content: space-between; align-items: center; gap: .5rem; }
.seg-tanda { font-size: .72rem; font-weight: 700; text-transform: uppercase; letter-spacing: .06em; color: var(--w); }
.seg-nama { font-size: 1.08rem; font-weight: 800; line-height: 1.25; margin: .6rem 0 .25rem 0; }
.seg-isi { font-size: .86rem; opacity: .72; margin-bottom: .5rem; }
.seg-saran { font-size: .86rem; margin-top: .55rem; opacity: .88; }
.chip { display: inline-block; padding: .1rem .55rem; border-radius: 999px; font-size: .76rem;
  margin: .12rem .25rem .12rem 0; border: 1px solid rgba(128,128,128,.4); }
.chip.naik { background: rgba(249,115,22,.16); border-color: rgba(249,115,22,.55); }
.chip.turun { background: rgba(99,102,241,.16); border-color: rgba(99,102,241,.55); }

/* ---------- peringatan keterbatasan */
.peringatan { border-radius: 16px; padding: .9rem 1.15rem; margin-top: 1.6rem; font-size: .9rem; line-height: 1.5;
  border: 1px solid rgba(245,158,11,.55); background: rgba(245,158,11,.12); }

/* ---------- sidebar */
.sb-judul { font-size: 1.05rem; font-weight: 800; margin: .1rem 0 .6rem 0; }
.sb-grid { display: grid; grid-template-columns: 1fr 1fr; gap: .55rem; margin-bottom: 1rem; }
.sb-kartu { border: 1px solid rgba(128,128,128,.30); background: rgba(128,128,128,.10); border-radius: 14px; padding: .6rem .75rem; }
.sb-angka { font-size: 1.35rem; font-weight: 800; line-height: 1.1; }
.sb-nama { font-size: .74rem; opacity: .7; }
.sb-langkah { font-size: .88rem; line-height: 1.55; margin: 0 0 1rem 0; padding-left: 1.15rem; }

/* ---------- tombol */
[data-testid="stFormSubmitButton"] button, button[kind="primaryFormSubmit"] {
  width: 100%; border: none; color: #fff; font-weight: 700; border-radius: 14px;
  background: linear-gradient(120deg, #0f766e, #2563eb 60%, #6d28d9); padding: .6rem 1rem; }
[data-testid="stFormSubmitButton"] button:hover { filter: brightness(1.1); color: #fff; }
[data-testid="stButton"] button { width: 100%; border-radius: 12px; font-size: .86rem; }
</style>"""
st.markdown(CSS, unsafe_allow_html=True)

# ------------------------------------------------------------------ data
PALET = ['#14b8a6', '#f59e0b', '#f43f5e', '#6366f1', '#22c55e', '#06b6d4', '#a855f7', '#eab308']
IKON = {'age': '🎂', 'avg_glucose_level': '🩸', 'bmi': '⚖️',
        'hypertension': '💓', 'heart_disease': '❤️'}
SINGKAT = {'age': 'Usia', 'avg_glucose_level': 'Glukosa', 'bmi': 'BMI',
           'hypertension': 'Hipertensi', 'heart_disease': 'Penyakit jantung'}

# Rentang isian dibuat lebih lebar daripada data pelatihan, karena glukosa dan BMI
# pada data pelatihan sudah dibatasi (IQR). Nilai di luar rentang pelatihan
# dipotong ke batas pelatihan sebelum diskalakan, dan pengguna diberi tahu.
BATAS_INPUT = {'age': (0.0, 120.0), 'avg_glucose_level': (30.0, 400.0), 'bmi': (8.0, 100.0)}
LANGKAH = {'age': 1.0, 'avg_glucose_level': 1.0, 'bmi': 0.1}

# Contoh cepat untuk mencoba aplikasi (hanya mengisi formulir, bukan label segmen)
CONTOH = [
    ('Usia 20 · glukosa 85 · BMI 20', {'age': 20.0, 'avg_glucose_level': 85.0, 'bmi': 20.0}),
    ('Usia 42 · glukosa 88 · BMI 38', {'age': 42.0, 'avg_glucose_level': 88.0, 'bmi': 38.0}),
    ('Usia 65 · glukosa 165 · BMI 32', {'age': 65.0, 'avg_glucose_level': 165.0, 'bmi': 32.0}),
    ('Usia 65 · glukosa 85 · BMI 26', {'age': 65.0, 'avg_glucose_level': 85.0, 'bmi': 26.0}),
]


@st.cache_resource
def muat():
    model = joblib.load('model/model.pkl')
    scaler = joblib.load('model/scaler.pkl')
    fitur = joblib.load('model/fitur.pkl')
    with open('model/segmen.json', encoding='utf-8') as f:
        info = json.load(f)
    return model, scaler, fitur, info


try:
    model, scaler, fitur, info = muat()
except FileNotFoundError:
    st.error('Berkas model belum ada. Jalankan dulu Bagian 6 pada notebook '
             '(05_model_final.ipynb).')
    st.stop()

NAMA = info['nama_segmen']
# Saran tindakan diisi di sel 6.3. Dipakai .get agar aplikasi tetap berjalan
# pada segmen.json lama yang belum memuatnya.
TINDAKAN = info.get('tindakan_disarankan', {})
PROFIL = pd.DataFrame(info['profil_relatif'])      # baris fitur, kolom klaster
MASUKAN = {m['kolom']: m for m in info['masukan']}


# --------------------------------------------------------------- pembantu
def esc(x) -> str:
    return html.escape(str(x))


def angka(x: float, desimal: int = 2) -> str:
    """Format angka gaya Indonesia: pemisah ribuan titik, desimal koma."""
    s = f'{x:,.{desimal}f}'
    return s.replace(',', '_').replace('.', ',').replace('_', '.')


def warna(nomor) -> str:
    return PALET[int(nomor) % len(PALET)]


def kata_posisi(z: float) -> str:
    a = abs(z)
    if a < 0.5:
        return 'dekat rata-rata'
    return ('jauh ' if a >= 1.5 else '') + ('di atas' if z > 0 else 'di bawah') + ' rata-rata'


def batang(z: float, rentang: float = 3.0) -> str:
    """Batang simpangan: titik tengah = rata-rata seluruh data."""
    z = max(min(z, rentang), -rentang)
    lebar = abs(z) / rentang * 50
    kiri = 50 if z >= 0 else 50 - lebar
    kelas = 'pos' if z >= 0 else 'neg'
    return (f'<div class="track"><div class="tengah"></div>'
            f'<div class="isi {kelas}" style="left:{kiri:.1f}%;width:{lebar:.1f}%"></div></div>')


def tulis(konten: str, sidebar: bool = False) -> None:
    (st.sidebar if sidebar else st).markdown(konten, unsafe_allow_html=True)


def kartu_segmen(nomor: str, aktif: bool) -> str:
    jml = info['jumlah_anggota'][nomor]
    persen = jml / info['jumlah_baris'] * 100
    chip = ''
    kuat = PROFIL[nomor].sort_values(key=abs, ascending=False)
    for f, v in kuat.items():
        if abs(v) >= 0.5:
            arah, kelas = ('naik', 'naik') if v > 0 else ('turun', 'turun')
            panah = '↑' if v > 0 else '↓'
            chip += f'<span class="chip {kelas}">{esc(SINGKAT.get(f, MASUKAN[f]["label"]))} {panah}</span>'
    saran = TINDAKAN.get(nomor, '')
    saran_html = f'<div class="seg-saran"><b>Saran:</b> {esc(saran)}</div>' if saran else ''
    tanda = '<span class="seg-tanda">Hasil Anda</span>' if aktif else ''
    return (f'<div class="kartu seg-kartu{" aktif" if aktif else ""}" style="--w:{warna(nomor)}">'
            f'<div class="seg-atas"><span class="lencana kecil">Segmen {esc(nomor)}</span>{tanda}</div>'
            f'<div class="seg-nama">{esc(NAMA[nomor])}</div>'
            f'<div class="seg-isi">{angka(jml, 0)} pasien · {angka(persen, 1)}% data pelatihan</div>'
            f'<div>{chip}</div>{saran_html}</div>')


def semua_segmen(terpilih: int | None) -> str:
    kartu = ''.join(kartu_segmen(n, terpilih is not None and int(n) == terpilih) for n in NAMA)
    return f'<div class="grid segmen">{kartu}</div>'


# ---------------------------------------------------------------- sidebar
tulis('<div class="sb-judul">Tentang model ini</div>'
      '<div class="sb-grid">'
      f'<div class="sb-kartu"><div class="sb-angka">{info["k"]}</div><div class="sb-nama">segmen</div></div>'
      f'<div class="sb-kartu"><div class="sb-angka">{len(fitur)}</div><div class="sb-nama">fitur</div></div>'
      f'<div class="sb-kartu"><div class="sb-angka">{info["silhouette"]:.3f}</div><div class="sb-nama">Silhouette</div></div>'
      f'<div class="sb-kartu"><div class="sb-angka">{info["davies_bouldin"]:.3f}</div><div class="sb-nama">Davies-Bouldin</div></div>'
      '</div>'
      '<div class="sb-judul">Cara memakai</div>'
      '<ol class="sb-langkah"><li>Isi data satu pasien, atau pilih contoh cepat.</li>'
      '<li>Tekan <b>Tentukan segmen</b>.</li>'
      '<li>Baca segmen, ciri khas, dan saran tindakannya.</li></ol>'
      '<div class="sb-judul">Tampilan</div>'
      '<div class="sb-nama" style="font-size:.84rem;line-height:1.5">Ubah mode terang atau gelap lewat '
      'menu di kanan atas: <b>Settings → Theme</b>. Tampilan menyesuaikan otomatis.</div>',
      sidebar=True)
st.sidebar.caption(
    f"Dilatih pada {angka(info['jumlah_baris'], 0)} baris data. Himpunan fitur "
    f"({info.get('himpunan_fitur', '-')}) ditetapkan lewat "
    f"{info.get('asal_keputusan', 'keputusan kelompok')}; "
    f"scikit-learn {info.get('versi_sklearn', '-')}."
)

# ------------------------------------------------------------------ judul
daftar = ', '.join(SINGKAT.get(f, MASUKAN[f]['label']) for f in fitur)
tulis('<div class="hero"><div class="hero-lencana">🩺 Proyek Akhir Pembelajaran Mesin · K-Means</div>'
      '<div class="hero-judul">Segmentasi Pasien</div>'
      f'<p class="hero-teks">Isi {len(fitur)} indikator ({esc(daftar)}) untuk <b>satu</b> pasien. '
      'Aplikasi menunjukkan segmen yang paling mirip dengan pola itu, ciri khasnya, '
      'dan posisi nilai Anda dibanding seluruh pasien.</p></div>')

# ------------------------------------------------------------------- form
tulis('<div class="judul-seksi">1. Isi data satu pasien</div>'
      '<p class="sub">Pilih contoh cepat atau isi sendiri. Nilai di luar rentang data pelatihan '
      'akan dipotong ke batas pelatihan.</p>')

for f in fitur:                                   # nilai awal formulir
    st.session_state.setdefault('in_' + f, float(MASUKAN[f]['awal']))


def terapkan(isi: dict) -> None:
    for f in fitur:
        st.session_state['in_' + f] = float(isi.get(f, MASUKAN[f]['awal']))


kolom_contoh = st.columns(len(CONTOH))
for i, (judul, isi) in enumerate(CONTOH):
    kolom_contoh[i].button(judul, key=f'contoh_{i}', on_click=terapkan, args=(isi,))

with st.form('satu_kasus'):
    kolom = st.columns(3)
    nilai = {}
    for i, f in enumerate(fitur):
        m = MASUKAN[f]
        judul = f"{IKON.get(f, '•')} {SINGKAT.get(f, m['label'])}" + (f" ({m['satuan']})" if m['satuan'] else '')
        bawah, atas = BATAS_INPUT.get(f, (float(m['min']), float(m['maks'])))
        langkah = LANGKAH.get(f, max((m['maks'] - m['min']) / 100, 0.001))
        nilai[f] = kolom[i % 3].number_input(
            judul,
            min_value=float(bawah),
            max_value=float(atas),
            step=float(langkah),
            format='%.1f',
            key='in_' + f,
            help=f"Rentang pada data pelatihan: {m['min']:,.2f} "
                 f"sampai {m['maks']:,.2f}",
        )
    kirim = st.form_submit_button('🔍 Tentukan segmen', type='primary')

# ------------------------------------------------------------------ hasil
if kirim:
    # Potong ke rentang data pelatihan agar nilai ekstrem diperlakukan sama seperti
    # saat model dilatih (pencilan dibatasi dengan IQR).
    dipakai = {}
    for f in fitur:
        m = MASUKAN[f]
        dipakai[f] = min(max(nilai[f], m['min']), m['maks'])
        if dipakai[f] != nilai[f]:
            st.warning(f"{m['label']} {nilai[f]:,.2f} berada di luar rentang data "
                       f"pelatihan ({m['min']:,.2f} sampai {m['maks']:,.2f}). "
                       f"Dihitung sebagai {dipakai[f]:,.2f}.")

    X = pd.DataFrame([dipakai])[fitur]    # urutan kolom dari fitur.pkl
    X_skala = scaler.transform(X)         # transform, BUKAN fit_transform
    klaster = int(model.predict(X_skala)[0])
    nomor = str(klaster)

    saran = TINDAKAN.get(nomor, '')
    saran_html = (f'<div class="saran"><b>Saran tindakan</b>{esc(saran)}</div>' if saran else '')
    tulis('<div class="judul-seksi">2. Hasil segmentasi</div>'
          f'<div class="hasil" style="--w:{warna(klaster)}">'
          '<div class="hasil-label">Pasien ini paling mirip dengan</div>'
          f'<div class="hasil-baris"><span class="lencana">Segmen {klaster}</span>'
          f'<span class="hasil-nama">{esc(NAMA[nomor])}</span></div>'
          f'{saran_html}'
          '<div class="catatan">Saran bersifat ilustratif pada tingkat segmen, bukan saran klinis.</div>'
          '</div>')

    # --- posisi nilai yang diisi terhadap rata-rata seluruh pasien
    kartu_nilai = ''
    for f in fitur:
        m = MASUKAN[f]
        z = (dipakai[f] - m['rata']) / m['sd'] if m['sd'] else 0.0
        satuan = f'<small>{esc(m["satuan"])}</small>' if m['satuan'] else ''
        info_klip = (f'<div class="metrik-info">Dihitung sebagai {angka(dipakai[f])}</div>'
                     if dipakai[f] != nilai[f] else '')
        kartu_nilai += (
            '<div class="kartu">'
            f'<div class="metrik-label">{IKON.get(f, "•")} {esc(m["label"])}</div>'
            f'<div class="metrik-nilai">{angka(nilai[f], 1)}{satuan}</div>'
            f'<div class="metrik-pos">{z:+.2f} SD · {kata_posisi(z)}</div>'
            f'{batang(z)}{info_klip}</div>')
    tulis('<div class="judul-seksi">Posisi nilai yang Anda isi</div>'
          '<p class="sub">Jarak nilai Anda dari rata-rata seluruh pasien, dalam satuan simpangan baku (SD).</p>'
          f'<div class="grid">{kartu_nilai}</div>')

    # --- ciri khas segmen dan komposisi segmen
    baris_ciri = ''
    kuat = PROFIL[nomor].sort_values(key=abs, ascending=False)
    for f, v in kuat.items():
        pendek = SINGKAT.get(f, MASUKAN[f]['label'])
        baris_ciri += (f'<div class="ciri"><div title="{esc(MASUKAN[f]["label"])}">{IKON.get(f, "•")} {esc(pendek)}</div>'
                       f'{batang(float(v))}<div class="ciri-z">{float(v):+.2f}</div></div>')
    tumpuk, legenda = '', ''
    for n_, nm in NAMA.items():
        jml = info['jumlah_anggota'][n_]
        persen = jml / info['jumlah_baris'] * 100
        redup = '' if int(n_) == klaster else 'opacity:.38;'
        tumpuk += f'<div style="width:{persen:.2f}%;background:{warna(n_)};{redup}" title="{esc(nm)}"></div>'
        tebal = 'font-weight:800;' if int(n_) == klaster else ''
        legenda += (f'<span style="{tebal}"><span class="titik" style="background:{warna(n_)}"></span>'
                    f'Segmen {esc(n_)} · {angka(persen, 1)}%</span>')
    tulis('<div class="judul-seksi">Mengapa segmen ini?</div>'
          '<div class="grid" style="grid-template-columns:repeat(auto-fit,minmax(320px,1fr))">'
          '<div class="kartu"><div class="ciri-judul">Ciri khas segmen (simpangan terhadap rata-rata)</div>'
          f'{baris_ciri}</div>'
          '<div class="kartu"><div class="ciri-judul">Porsi segmen pada data pelatihan</div>'
          f'<div class="tumpuk">{tumpuk}</div><div class="legenda">{legenda}</div></div></div>')

    tulis('<div class="judul-seksi">Seluruh segmen</div>'
          '<p class="sub">Segmen hasil Anda diberi bingkai berwarna.</p>' + semua_segmen(klaster))

    with st.expander('Lihat tabel profil lengkap semua segmen'):
        st.caption('Simpangan rata-rata segmen terhadap rata-rata seluruh pasien, '
                   'dalam satuan simpangan baku.')
        tampil = PROFIL.copy()
        tampil.index = [MASUKAN[f]['label'] for f in tampil.index]
        tampil.columns = [f'Segmen {c}' + (' (terpilih)' if int(c) == klaster else '')
                          for c in tampil.columns]
        st.dataframe(tampil)
else:
    tulis('<div class="judul-seksi">Segmen yang dikenali model</div>'
          '<p class="sub">Isi formulir di atas, lalu tekan tombol untuk melihat segmen yang paling mirip.</p>'
          + semua_segmen(None))

tulis(f'<div class="peringatan">⚠️ <b>Catatan penting.</b> {esc(info["keterbatasan"])}</div>')
