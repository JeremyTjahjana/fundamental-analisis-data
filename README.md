# Optimalisasi Pemantauan Penjualan & Kategori Produk UMKM (Analisis Data E-Commerce)

Proyek ini disusun untuk peran **Data Science** dalam tim solusi UMKM (bekerja sama dengan **Dasbor Pemantau Bisnis** dan **Tim Gen AI**). Notebook `Proyek_Analisis_Data.ipynb` mengolah transaksi pesanan berstatus `delivered` selama **Januari 2017–Januari 2018** dengan metrik nilai penjualan produk bersih (`price`, tanpa ongkos kirim).

---

## 1. Masalah UMKM & Peran Data dalam Solusi Tim

### Masalah UMKM yang Diselesaikan
Pelaku **UMKM ritel/e-commerce** yang mengelola banyak produk dan transaksi harian sering mengalami tiga kendala utama:
1. **Sulit memantau penjualan produk murni:** Pemilik usaha kerap hanya melihat total uang masuk (termasuk ongkos kirim), sehingga perkembangan omzet produk murni antarbulan tidak terlihat akurat.
2. **Alokasi stok dan promosi belum berbasis kontribusi kategori:** Tanpa peringkat kontribusi per kategori, stok barang dan promosi sering tidak diprioritaskan pada kategori penyumbang omzet terbesar.
3. **Keterlambatan membaca fluktuasi musiman:** Lonjakan tajam di masa kampanye (seperti akhir tahun) maupun penurunan drastis pada bulan berikutnya sering tidak terantisipasi lebih awal.

### Peran Data dalam Solusi Tim
- **Data Wrangling & Validasi:** Membersihkan data transaksi multi-tabel, memfilter status `delivered`, memisahkan `price` dari ongkos kirim, menangani kategori kosong (`unknown`), serta memvalidasi rekonsiliasi angka (`selisih = 0.00`).
- **Dasbor Pemantau Bisnis (Streamlit):** Menyajikan KPI ringkas (*nilai penjualan, pesanan unik, AOV, kategori teratas*), tren bulanan, serta filter rentang tanggal dan kategori produk melalui `dashboard/main_data.csv`.
- **Penyediaan Data Terstruktur untuk Tim Gen AI:** Menyediakan ringkasan metrik bulanan, peringkat kategori, dan konteks JSON terstruktur di folder `outputs/` (`genai_sales_summary.json`) sebagai *grounded context* agar asisten Gen AI menghasilkan rekomendasi bisnis yang faktual dan konsisten.

---

## 2. Pertanyaan Bisnis

1. **Tren & Musiman Penjualan:** Bagaimana tren bulanan nilai penjualan produk murni (kolom `price` tanpa ongkos kirim) dari pesanan `delivered` selama Januari 2017 hingga Januari 2018, serta pada bulan apa terjadi lonjakan dan penurunan paling tajam?
2. **Konsentrasi Kategori Produk:** Kategori produk apa saja yang menyumbang nilai penjualan terbesar selama periode analisis, dan berapa kontribusi tiga kategori teratas terhadap total penjualan?

---

## 3. Sumber Data Publik, Label, & Keterbatasan Penggunaan

> **Label Sumber Data:** `DATA_PUBLIK_PROKSI` — **Brazilian E-Commerce Public Dataset by Olist** (Kaggle), tersimpan pada folder `data/`.

Karena data primer transaksi langsung dari mitra UMKM belum tersedia/belum mencukupi, dataset publik ini dipilih sebagai **proksi** karena sama-sama merepresentasikan ekosistem marketplace multi-penjual dan multi-kategori.

**Keterbatasan Penggunaan:**
- Periode transaksi historis (**Januari 2017 – Januari 2018**), bukan data *real-time* saat ini.
- Nilai transaksi menggunakan satuan historis marketplace Brasil (bukan Rupiah dan belum memasukkan potongan administrasi marketplace Indonesia saat ini).
- Hasil analisis, dasbor, dan konteks Gen AI ditujukan untuk validasi alur solusi tim sebelum diganti dengan data primer UMKM.

*(Catatan teknis submission: tabel `geolocation` dan `order_reviews` dikeluarkan dari folder `data/` karena tidak digunakan untuk menjawab dua pertanyaan bisnis dan agar ukuran arsip ZIP memenuhi batas 25 MB.)*

---

## 4. Ringkasan Temuan & Hasil Analisis

- **Total Nilai Penjualan (Delivered, Jan 2017 – Jan 2018):** `6.887.547,01` dari `50.497` pesanan unik (`57.593` item; rata-rata per pesanan / AOV `136,40`).
- **Tren Bulanan:** Tumbuh dari `111.798,36` (Januari 2017) menjadi `924.645,00` (Januari 2018), dengan puncak tertinggi pada **November 2017** (`987.765,37`, naik `+52,4%` MoM) dan penurunan terbesar pada **Desember 2017** (`726.033,19`, turun `-26,5%` MoM).
- **Kategori Teratas:** Dari 73 kategori, **`bed_bath_table`** (`566.005,05` / `8,22%`), **`watches_gifts`** (`549.131,95` / `7,97%`), dan **`health_beauty`** (`545.238,60` / `7,92%`) menyumbang **24,1%** dari total penjualan (10 kategori teratas menyumbang **62,8%**).

---

## 5. Artefak Data untuk Tim Lain & Kamus Data (*Data Dictionary*)

| Berkas Keluaran | Konsumen | Cara Penggunaan |
|---|---|---|
| `dashboard/main_data.csv` | **Dasbor Streamlit** | Dimuat oleh `dashboard/dashboard.py` untuk menampilkan KPI dan filter interaktif tanggal & kategori. |
| `outputs/monthly_sales_summary.csv` | **Tim Gen AI & Bisnis** | Tabel 13 bulan berisi `total_sales`, `order_count`, `item_count`, `aov`, dan `growth_pct` (MoM). |
| `outputs/category_sales_summary.csv` | **Tim Gen AI & Bisnis** | Peringkat seluruh 73 kategori beserta `total_sales`, `order_count`, dan `share_pct`. |
| `outputs/genai_sales_summary.json` | **Tim Gen AI** | Berkas JSON ringkas (*prompt-ready*) yang sudah memuat metadata `DATA_PUBLIK_PROKSI`, keterbatasan data, KPI utama, tren bulanan, dan top 10 kategori. |

### Kamus Data `dashboard/main_data.csv`
| Kolom | Tipe Data | Deskripsi | Aturan / Contoh |
|---|---|---|---|
| `order_id` | `string` | ID unik pesanan | Hanya pesanan berstatus `delivered` (`00010242fe8c5a6d1ba2dd792cb16214`) |
| `order_purchase_timestamp` | `datetime` | Waktu pembelian oleh pelanggan | Rentang `2017-01-01` s.d. `2018-01-31` |
| `price` | `float` | Nilai harga item produk (tanpa ongkir) | Selalu `> 0` (`58.90`) |
| `category_name` | `string` | Kategori produk dalam bahasa Inggris | Nilai kosong diisi `unknown` (`bed_bath_table`) |

---

## 6. Struktur Folder & Cara Menjalankan Dasbor

```text
Submission/
├── Proyek_Analisis_Data.ipynb   # Notebook utama (wrangling, EDA, validasi, ekspor tim)
├── README.md                    # Dokumentasi masalah UMKM, data dictionary, & panduan
├── requirements.txt             # Dependensi Python
├── url.txt                      # Tautan publik Streamlit
├── data/                        # Dataset publik Olist (7 file CSV)
├── dashboard/
│   ├── dashboard.py             # Aplikasi Streamlit interaktif
│   └── main_data.csv            # Dataset bersih untuk dasbor
└── outputs/                     # Artefak ringkasan siap-pakai untuk Tim Gen AI
    ├── monthly_sales_summary.csv
    ├── category_sales_summary.csv
    └── genai_sales_summary.json
```

### Menjalankan Secara Lokal
Dari dalam folder `Submission`:

```bash
python -m pip install -r requirements.txt
streamlit run dashboard/dashboard.py
```

### Mempublikasikan Dasbor ke Streamlit Community Cloud (Gratis)
1. Push folder `Submission/` ke repositori GitHub (publik atau privat).
2. Buka [share.streamlit.io](https://share.streamlit.io/) dan login dengan akun GitHub.
3. Klik **Create app** $\rightarrow$ pilih repositori & branch (`main`), lalu arahkan **Main file path** ke `dashboard/dashboard.py` (atau `Submission/dashboard/dashboard.py` bila root repo di folder induk).
4. Klik **Deploy** — Streamlit Cloud otomatis memasang paket dari `requirements.txt` dan menerbitkan aplikasi di URL `*.streamlit.app`.

Dashboard URL: https://jeremytjahjana-fundamental-analysis-data.streamlit.app/
