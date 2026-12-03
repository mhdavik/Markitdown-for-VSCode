# MarkItDown Converter Script

Script sederhana berbasis Python untuk mengonversi berbagai jenis file (seperti PDF, Word, dll.) menjadi format Markdown (.md) menggunakan library `markitdown`.

## 🚀 Fitur
- Mengonversi file input menjadi file Markdown secara otomatis.
- Mendukung berbagai format file yang didukung oleh library `markitdown`.
- Antarmuka berbasis CLI yang mudah digunakan.

## 🛠️ Prasyarat
Sebelum memulai, pastikan Anda telah menginstal:
- [Python](https://www.python.org/) (Versi 3.8 atau lebih baru direkomendasikan).
- [pip](https://pip.pypa.io/en/stable/) (Package installer untuk Python).

## 📦 Instalasi

1. **Clone repositori ini** (atau unduh kodenya):
   ```bash
   git clone <url-repositori-anda>
   cd "VSCode Markitdown"
   ```

2. **Instal library `markitdown`**:
   Buka terminal atau command prompt, lalu jalankan perintah berikut:
   ```bash
   pip install markitdown
   ```

## 📖 Cara Penggunaan

1. **Jalankan script**:
   Buka terminal di dalam folder proyek, lalu jalankan perintah:
   ```bash
   python main-markitdown.py
   ```

2. **Masukkan Nama File**:
   Script akan meminta Anda untuk memasukkan nama file beserta ekstensinya.
   *Contoh:* `data-sorting.pdf`

3. **Selesai**:
   Script akan memproses file tersebut dan menyimpan hasilnya di folder yang sama dengan ekstensi `.md`.
   *Contoh output:* `data-sorting.md`

## 📄 Contoh
Jika Anda memiliki file `materi-pertemuan-10.pdf`, cukup jalankan script dan ketik `materi-pertemuan-10.pdf` saat diminta. Script akan menghasilkan file `materi-pertemuan-10.md`.

## 📝 Lisensi
[Pilih lisensi Anda, misal: MIT]
