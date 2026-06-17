# Aplikasi Penghasilan Bulanan

Aplikasi Penghasilan Bulanan adalah program desktop berbasis GUI yang digunakan untuk mencatat, mengelola, menghitung, mencari, mengurutkan, dan membuat laporan data penghasilan bulanan. Program ini dibuat menggunakan **Python**, **Tkinter**, dan **ttkbootstrap** agar tampilan aplikasi lebih modern dibandingkan Tkinter standar.

Program ini cocok digunakan untuk simulasi manajemen data sederhana, khususnya data pendapatan, biaya, dan laba dari beberapa sumber penghasilan.

---

## Fitur

### 1. Tambah Data Penghasilan
Pengguna dapat menambahkan data baru melalui form input yang berisi:

- Nama
- Kategori
- Pendapatan
- Biaya

Setelah data ditambahkan, program akan langsung menampilkan data tersebut ke dalam tabel.

### 2. Edit Data Terpilih
Pengguna dapat memilih data dari tabel, lalu mengubah isi data melalui form yang tersedia.

Data yang dapat diedit:

- Nama
- Kategori
- Pendapatan
- Biaya

### 3. Hapus Data Terpilih
Pengguna dapat menghapus data tertentu dari tabel. Sebelum data dihapus, program akan menampilkan kotak konfirmasi agar pengguna tidak menghapus data secara tidak sengaja.

### 4. Pencarian Data
Program menyediakan fitur pencarian berdasarkan:

- Nama
- Kategori

Pencarian dilakukan menggunakan keyword yang dimasukkan oleh pengguna.

### 5. Pengurutan Data Berdasarkan Laba
Program dapat mengurutkan data berdasarkan nilai laba terbesar ke terkecil.

Laba dihitung menggunakan rumus:

```text
Laba = Pendapatan - Biaya
```

### 6. Ringkasan Total
Program menampilkan ringkasan otomatis berupa:

- Total pendapatan
- Total biaya
- Total laba
- Jumlah data

Ringkasan akan diperbarui setiap kali data ditambah, diedit, dihapus, dicari, atau diurutkan.

### 7. Export Laporan CSV
Program dapat membuat laporan bulanan dalam format `.csv`. File laporan berisi:

- Nama
- Kategori
- Pendapatan
- Biaya
- Laba
- Total pendapatan
- Total biaya
- Total laba

---

## Struktur File

Struktur project sederhana:

```text
project-aplikasi-penghasilan/
│
├── Perfect_ttkbootstrap.py
├── README.md
└── laporan_<bulan>.csv
```

Keterangan:

| File | Fungsi |
|---|---|
| `Perfect_ttkbootstrap.py` | File utama program aplikasi GUI. |
| `README.md` | Dokumentasi pengenalan program. |
| `laporan_<bulan>.csv` | File laporan hasil export dari aplikasi. File ini muncul setelah pengguna membuat laporan. |

---

## Struktur Program

Secara umum, program terdiri dari beberapa bagian utama:

```text
Perfect_ttkbootstrap.py
│
├── Import library
│   ├── csv
│   ├── os
│   ├── tkinter
│   └── ttkbootstrap
│
├── Class Penghasilan
│   ├── Menyimpan data nama
│   ├── Menyimpan data kategori
│   ├── Menyimpan data pendapatan
│   ├── Menyimpan data biaya
│   └── Menghitung laba
│
├── Class AplikasiPenghasilan
│   ├── Membuat window utama
│   ├── Membuat layout GUI
│   ├── Membuat form input
│   ├── Membuat tombol aksi
│   ├── Membuat tabel data
│   ├── Validasi input
│   ├── Tambah data
│   ├── Edit data
│   ├── Hapus data
│   ├── Cari data
│   ├── Sorting data
│   ├── Hitung total laba
│   └── Export laporan CSV
│
└── Main program
    └── Menjalankan aplikasi
```

---

## Instalasi

### 1. Pastikan Python Sudah Terinstall
Cek versi Python dengan perintah:

```bash
python --version
```

atau:

```bash
py --version
```

Disarankan menggunakan Python versi 3.10 atau lebih baru.

### 2. Install Library yang Dibutuhkan
Program membutuhkan library `ttkbootstrap`.

Jalankan perintah berikut di terminal:

```bash
pip install ttkbootstrap
```

Jika perintah `pip` tidak terbaca, gunakan:

```bash
python -m pip install ttkbootstrap
```

atau:

```bash
py -m pip install ttkbootstrap
```

### 3. Library Bawaan Python
Library berikut sudah tersedia secara default di Python, sehingga tidak perlu diinstall manual:

- `tkinter`
- `csv`
- `os`

---

## Cara Menjalankan Program

### 1. Buka Terminal di Folder Project
Masuk ke folder tempat file program disimpan.

Contoh:

```bash
cd path/ke/folder/project
```

### 2. Jalankan File Python
Gunakan perintah:

```bash
python Perfect_ttkbootstrap.py
```

atau:

```bash
py Perfect_ttkbootstrap.py
```

Jika berhasil, akan muncul window aplikasi dengan judul:

```text
Aplikasi Penghasilan Bulanan
```

---

## Alur Penggunaan Aplikasi

1. Isi form data penghasilan.
2. Klik tombol **Tambah Data**.
3. Data akan masuk ke tabel.
4. Pilih data di tabel jika ingin mengedit atau menghapus.
5. Gunakan kolom pencarian untuk mencari data berdasarkan nama atau kategori.
6. Klik **Urutkan Berdasarkan Laba** untuk mengurutkan data dari laba terbesar.
7. Isi bulan laporan.
8. Klik **Buat Laporan CSV** untuk menyimpan laporan.

---

## Algoritma yang Digunakan

### 1. Validasi Input
Sebelum data diproses, program mengecek apakah semua field sudah diisi.

Validasi yang dilakukan:

- Nama tidak boleh kosong.
- Kategori tidak boleh kosong.
- Pendapatan tidak boleh kosong.
- Biaya tidak boleh kosong.
- Pendapatan harus berupa angka bulat positif.
- Biaya harus berupa angka bulat positif.

Jika input tidak valid, program akan menampilkan pesan peringatan.

---

### 2. Perhitungan Laba
Setiap data penghasilan memiliki nilai laba.

Rumus:

```text
Laba = Pendapatan - Biaya
```

Contoh:

```text
Pendapatan = 2.000.000
Biaya      = 500.000
Laba       = 1.500.000
```

---

### 3. Linear Search
Fitur pencarian menggunakan algoritma **linear search**.

Program mengecek data satu per satu dari awal sampai akhir, lalu mencocokkan keyword dengan nama atau kategori.

Konsep sederhana:

```text
Untuk setiap data:
    jika keyword ada di nama atau kategori:
        masukkan data ke hasil pencarian
```

Kelebihan:

- Mudah dipahami.
- Cocok untuk jumlah data kecil sampai menengah.

Kekurangan:

- Semakin banyak data, proses pencarian semakin lama karena data dicek satu per satu.

---

### 4. Insertion Sort
Program menggunakan **insertion sort** untuk mengurutkan data berdasarkan laba terbesar ke terkecil.

Konsep sederhana:

```text
Mulai dari data kedua.
Bandingkan dengan data sebelumnya.
Geser data yang labanya lebih kecil.
Letakkan data pada posisi yang benar.
```

Urutan sorting:

```text
Laba terbesar → laba terkecil
```

Kelebihan:

- Mudah dipahami.
- Cocok untuk pembelajaran algoritma dasar.
- Efisien untuk data berukuran kecil.

Kekurangan:

- Kurang efisien untuk data yang sangat besar.

Kompleksitas waktu:

```text
Best Case    : O(n)
Average Case : O(n²)
Worst Case   : O(n²)
```

---

### 5. Agregasi Total
Program menghitung total pendapatan, total biaya, dan total laba menggunakan proses iterasi.

Konsep sederhana:

```text
Total pendapatan = jumlah semua pendapatan
Total biaya      = jumlah semua biaya
Total laba       = total pendapatan - total biaya
```

---

### 6. Export CSV
Program menggunakan modul `csv` untuk membuat file laporan.

Data yang disimpan ke CSV:

- Nama
- Kategori
- Pendapatan
- Biaya
- Laba
- Total akhir

Format CSV dipilih karena mudah dibuka menggunakan aplikasi spreadsheet seperti Microsoft Excel, Google Sheets, dan LibreOffice Calc.

---

## Tools yang Diperlukan

### 1. Python
Digunakan sebagai bahasa pemrograman utama.

### 2. Tkinter
Digunakan untuk membuat GUI dasar seperti window, entry, label, dan messagebox.

### 3. ttkbootstrap
Digunakan untuk mempercantik tampilan GUI dengan tema modern dan komponen yang lebih rapi.

### 4. Code Editor
Gunakan salah satu editor berikut:

- Visual Studio Code
- PyCharm
- Sublime Text
- IDLE Python

### 5. Terminal atau Command Prompt
Digunakan untuk menjalankan program dan menginstall library.

### 6. Spreadsheet Viewer
Digunakan untuk membuka hasil laporan CSV.

Contoh aplikasi:

- Microsoft Excel
- Google Sheets
- LibreOffice Calc

---

## Catatan Penting

Data yang dimasukkan ke aplikasi hanya tersimpan sementara di memori program. Jika aplikasi ditutup, data akan hilang kecuali pengguna sudah mengekspor data ke file CSV.

Artinya, tombol **Buat Laporan CSV** adalah fitur penting jika pengguna ingin menyimpan hasil input secara permanen.

---

## Kesimpulan

Aplikasi Penghasilan Bulanan adalah aplikasi GUI sederhana yang membantu pengguna mengelola data penghasilan, menghitung laba, mencari data, mengurutkan data, dan membuat laporan CSV.

Program ini juga cocok digunakan sebagai contoh penerapan:

- GUI Python
- OOP sederhana
- CRUD data
- Validasi input
- Linear search
- Insertion sort
- Export file CSV
