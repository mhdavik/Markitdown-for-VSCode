from markitdown import MarkItDown
from pathlib import Path

namaFile = input("Masukkan nama file beserta ekstensinya: ")
input_path = Path(namaFile)
md = MarkItDown()
try:
    with open(input_path, "rb") as f:
        result = md.convert(f)
        output_path = input_path.with_suffix(".md")

        with open(output_path, "w", encoding="utf-8") as f_out:
            f_out.write(result.markdown)

        print(f"Berhasil! Hasil disimpan ke: {output_path}")
except FileNotFoundError:
    print(f"Error: File '{namaFile}' tidak ditemukan.")
except Exception as e:
    print(f"Terjadi kesalahan: {e}")