# 💻 Laporan Analisis Data Penjualan 

Proyek ini melakukan analisis data penjualan sederhana menggunakan Python, khususnya dengan **Pandas** untuk manipulasi data dan **Matplotlib** serta **Seaborn** untuk visualisasi.

## Tujuan Analisis

Tujuan dari analisis ini adalah untuk:
1.  **Memahami struktur dan kualitas data** penjualan.
2.  **Menghitung dan mengidentifikasi** produk terlaris berdasarkan jumlah penjualan.
3.  **Menerapkan simulasi diskon** dan menghitung pendapatan bersih.
4.  **Memvisualisasikan total pendapatan** kotor dan bersih per produk.
5.  **Memvisualisasikan tren pendapatan** dari waktu ke waktu (mingguan).

---

## 📦 Library yang Digunakan

| Library | Fungsi Utama |
| :--- | :--- |
| **Pandas** (`pd`) | Manipulasi dan analisis data tabular (seperti *spreadsheet*). |
| **NumPy** (`np`) | Dukungan untuk *array* dan operasi numerik berkecepatan tinggi. |
| **Matplotlib** (`plt`) | Dasar pembuatan plot statis dan interaktif. |
| **Seaborn** (`sns`) | Pembuatan visualisasi statistik yang lebih menarik dan informatif, dibangun di atas Matplotlib. |

---

## 📊 Langkah-Langkah Analisis

### 1. Persiapan Data (Data Loading & Cleaning)

Data penjualan dimuat dari file **`Data_Penjualan_Toko_Online.csv`** ke dalam DataFrame Pandas (`df`).

* **Pengecekan Awal:** Menampilkan 5 baris pertama (`df.head()`) dan ringkasan informasi (`df.info()`).
* **Data Cleaning:** Melakukan pengecekan nilai kosong (`df.isnull().sum()`) dan menghapus baris yang mengandung nilai hilang (`df.dropna()`).

### 2. Analisis Statistik dan Produk Terlaris

* **Statistik Deskriptif:** Menampilkan ringkasan statistik untuk kolom numerik (Harga, Jumlah, Pendapatan) menggunakan `df.describe()`.
* **Produk Terlaris:** Mengidentifikasi produk dengan jumlah penjualan terbanyak dengan mengelompokkan data berdasarkan produk dan menjumlahkan kolom `Jumlah`.

### 3. Perhitungan Pendapatan Bersih (Simulasi Diskon)

* Menambahkan kolom baru **Diskon** dengan nilai **0.10** (10%).
* Menghitung **Pendapatan Bersih** menggunakan formula:
    $$\text{Pendapatan Bersih} = \text{Pendapatan} - (\text{Pendapatan} \times \text{Diskon})$$

### 4. Visualisasi Data

Visualisasi ini membantu mengidentifikasi produk yang paling menguntungkan dan melihat pola penjualan dari waktu ke waktu.

* **Visualisasi 1: Total Pendapatan Bersih per Produk**
    * Plot: Bar plot (`sns.barplot`)
    * Fungsi: Menunjukkan total pendapatan setelah dipotong diskon.
* **Visualisasi 2: Total Pendapatan per Produk**
    * Plot: Bar plot (`sns.barplot`)
    * Fungsi: Menunjukkan total pendapatan kotor dari setiap produk.
* **Visualisasi 3: Tren Pendapatan Mingguan**
    * Plot: Line plot (`sns.lineplot`)
    * Fungsi: Menunjukkan fluktuasi dan tren pendapatan seiring berjalannya waktu.

### 5. Penyimpanan Hasil Analisis

Data hasil analisis disimpan kembali ke dalam format CSV:

* **`analisis_diskon.csv`**: File yang berisi data asli ditambah kolom **Diskon** dan **Pendapatan Bersih**.
* **`hasil_analisis_penjualan.csv`**: File yang berisi data hasil analisis lengkap.

---

## ❓ Jawaban Pertanyaan Kunci

### 1. Apa fungsi library pandas dalam analisis data?
Pandas berfungsi sebagai **alat utama untuk manipulasi dan analisis data tabular** (seperti tabel atau spreadsheet) di Python. Pandas menyediakan struktur data `DataFrame` dan `Series` yang memungkinkan pembersihan, pemrosesan, dan analisis data dengan mudah dan efisien, termasuk pengelompokan data (`groupby`) dan perhitungan statistik.

### 2. Apa perbedaan antara Matplotlib dan Seaborn?
| Fitur | Matplotlib | Seaborn |
| :--- | :--- | :--- |
| **Dasar** | Library dasar untuk membuat plot statis, animasi, dan interaktif. | Dibangun di atas Matplotlib, fokus pada visualisasi statistik. |
| **Sintaks** | Lebih panjang dan membutuhkan kontrol detail untuk estetika. | Lebih ringkas, menghasilkan visualisasi yang lebih menarik dan informatif secara *default*. |
| **Fokus** | Kontrol penuh atas setiap elemen plot. | Pembuatan plot statistik yang kompleks dengan cepat (misalnya Barplot, Violin Plot, Heatmap). |

### 3. Mengapa perlu melakukan data cleaning sebelum analisis?
Data cleaning (pembersihan data) diperlukan untuk memastikan **akurasi, konsistensi, dan keandalan hasil analisis**. Data mentah sering mengandung nilai hilang (`NaN`), *outlier*, dan inkonsistensi. Jika data bermasalah ini tidak diatasi, hal itu dapat menyebabkan bias pada perhitungan statistik, *error* pada visualisasi, dan kesimpulan analisis yang keliru.

### 4. Fungsi apa yang digunakan untuk menampilkan 5 data pertama dari DataFrame?
Fungsi yang digunakan adalah **`df.head()`**.

### 5. Bagaimana cara menyimpan data hasil analisis ke file CSV?
Cara menyimpan DataFrame (`df`) ke file CSV adalah menggunakan fungsi **`.to_csv()`**.
Contoh: `df.to_csv("nama_file_baru.csv", index=False)`
Parameter `index=False` digunakan untuk mencegah indeks baris DataFrame ikut tersimpan sebagai kolom di file CSV.

---

# Output dari Program
<img width="1920" height="1008" alt="Screenshot 2025-11-15 211554" src="https://github.com/user-attachments/assets/db7d8aa2-0502-4981-8a57-bc70af16ec19" />
<img width="1920" height="1008" alt="Screenshot 2025-11-15 211606" src="https://github.com/user-attachments/assets/fccf08c6-a2bd-4112-ae0b-d93c8a1ab262" />

---

# Grafik
<img width="1920" height="1008" alt="Screenshot 2025-11-15 211502" src="https://github.com/user-attachments/assets/986644ac-b709-4da2-a55f-4e6dfbb9a040" />
<img width="1920" height="1008" alt="Screenshot 2025-11-15 211522" src="https://github.com/user-attachments/assets/0cee2c22-a85d-4aa7-aa50-0b435f63efd7" />
<img width="1920" height="1008" alt="Screenshot 2025-11-15 211537" src="https://github.com/user-attachments/assets/8b451f5f-830d-4d37-9811-fd3d33bffbbc" />

