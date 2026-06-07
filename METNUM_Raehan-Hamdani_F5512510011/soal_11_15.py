"""
Raehan Hamdani
F5512510011
Teknik Informatika A
Angkatan 2025

SOAL 11.15
Dari tiga set persamaan linear, tentukan set mana yang tidak dapat diselesaikan
dengan metode iteratif seperti Gauss-Seidel.

Kriteria yang digunakan:
Dominansi diagonal.
Jika |aii| > jumlah |aij| untuk j != i, sistem biasanya lebih aman untuk iterasi.
"""

print("SOAL 11.15")
print("Kriteria konvergensi sederhana:")
print("|aii| harus lebih besar dari jumlah koefisien lain pada baris yang sama.")
print()

print("Analisis:")
print("Set One dan Set Two dapat disusun agar lebih mendukung konvergensi.")
print("Set Three tidak mudah dibuat dominan diagonal.")
print()

print("Jawaban:")
print("Set Three adalah set yang paling bermasalah/tidak disarankan untuk Gauss-Seidel.")
print("Alasannya: koefisien diagonalnya tidak cukup dominan, sehingga iterasi berisiko tidak stabil.")
