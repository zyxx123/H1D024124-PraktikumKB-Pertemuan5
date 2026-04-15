# Sistem Pakar Diagnosa Penyakit THT

Repository ini berisi implementasi program sistem pakar untuk mendiagnosa penyakit pada area Telinga, Hidung, dan Tenggorokan (THT). Program ini dikembangkan guna memenuhi penugasan Acara Praktikum 5 (Sistem Pakar 2) pada mata kuliah Praktikum Kecerdasan Buatan.

Aplikasi ini dibangun menggunakan bahasa pemrograman Python dan memanfaatkan library bawaan Tkinter untuk penyediaan antarmuka grafis (Graphical User Interface).

## Deskripsi Program

Sistem pakar ini bekerja dengan cara menerima input berupa sekumpulan gejala yang dialami oleh pengguna. Berdasarkan basis pengetahuan (knowledge base) yang telah dikonfigurasi ke dalam sistem, program akan melakukan perhitungan irisan (intersection) antara gejala input dengan gejala spesifik dari masing-masing penyakit.

Hasil akhir yang ditampilkan adalah prediksi penyakit dengan persentase kecocokan tertinggi berdasarkan data aturan (rules) yang ada.

## Fitur Utama

- **Antarmuka Interaktif**: Menggunakan GUI yang memisahkan halaman konfirmasi (Halaman Awal) dan halaman utama diagnosa.
- **Daftar Gejala Dinamis**: Terdapat 37 gejala penyakit THT yang dapat dipilih secara multipel menggunakan checkbox, dilengkapi dengan fitur scroll untuk kemudahan navigasi.
- **Kalkulasi Akurasi (Persentase)**: Sistem tidak hanya menampilkan satu hasil mutlak, melainkan menampilkan hingga 3 (tiga) probabilitas penyakit teratas berdasarkan bobot kecocokan persentase.
- **Sistem Reset Otomatis**: Fitur pembersihan input secara otomatis ketika pengguna kembali ke halaman awal.

## Prasyarat Lingkungan

Program ini berjalan pada lingkungan standar Python dan tidak memerlukan instalasi pustaka (library) eksternal tambahan dari pip.

- Python 3.x  
- Tkinter (Secara default sudah terintegrasi pada instalasi Python)

## Cara Menjalankan Program

1. Lakukan clone pada repository ini ke direktori lokal Anda:

   ```bash
   git clone https://github.com/[UsernameGitHubAnda]/NIM-PraktikumKB-Pertemuan5.git
