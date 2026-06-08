"""
SOAL 11.14

Redraw Fig. 11.5 untuk kasus ketika kemiringan garis adalah 1 dan -1.
Apa hasil penerapan metode Gauss-Seidel pada sistem seperti itu?

Contoh sistem:
Garis 1: y = x
Garis 2: y = -x + 1

Slope garis 1 = 1
Slope garis 2 = -1

Solusi sebenarnya:
y = x
y = -x + 1

Maka:
x = -x + 1
2x = 1
x = 0.5
y = 0.5

Jadi solusi sebenarnya adalah (0.5, 0.5).

Namun, ketika diterapkan metode Gauss-Seidel,
iterasi akan berosilasi atau bolak-balik.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import math


print("=" * 70)
print("SOAL 11.14")
print("=" * 70)

print("\nDiketahui dua garis dengan slope 1 dan -1:")
print("Garis 1 : y = x")
print("Garis 2 : y = -x + 1")

print("\nSlope:")
print("m1 = 1")
print("m2 = -1")

print("\nLangkah 1: Cari solusi sebenarnya")
print("Karena y = x dan y = -x + 1, maka:")
print("x = -x + 1")
print("2x = 1")
print("x = 0.5")
print("Karena y = x, maka y = 0.5")

x_solusi = 0.5
y_solusi = 0.5

print(f"\nSolusi sebenarnya adalah: ({x_solusi}, {y_solusi})")

print("\nLangkah 2: Bentuk rumus iterasi Gauss-Seidel")
print("Dari y = x, kita tulis:")
print("x_baru = y_lama")
print()
print("Dari y = -x + 1, kita tulis:")
print("y_baru = 1 - x_baru")
print()
print("Catatan:")
print("Pada Gauss-Seidel, y_baru menggunakan x_baru yang sudah dihitung.")

print("\nLangkah 3: Mulai iterasi")
print("Ambil tebakan awal:")
print("x0 = 0")
print("y0 = 0")

x = 0.0
y = 0.0

print("\nTabel Iterasi Gauss-Seidel")
print("-" * 70)
print(f"{'Iterasi':<10}{'x':<15}{'y':<15}{'Jarak ke solusi':<20}")
print("-" * 70)

jarak = math.sqrt((x - x_solusi) ** 2 + (y - y_solusi) ** 2)
print(f"{0:<10}{x:<15.6f}{y:<15.6f}{jarak:<20.6f}")

jumlah_iterasi = 6

for i in range(1, jumlah_iterasi + 1):
    x_baru = y
    y_baru = 1 - x_baru

    x = x_baru
    y = y_baru

    jarak = math.sqrt((x - x_solusi) ** 2 + (y - y_solusi) ** 2)

    print(f"{i:<10}{x:<15.6f}{y:<15.6f}{jarak:<20.6f}")

print("-" * 70)

print("\nAnalisis:")
print("Hasil iterasi bergerak bolak-balik:")
print("(0, 1) -> (1, 0) -> (0, 1) -> (1, 0) -> ...")
print()
print("Padahal solusi sebenarnya adalah:")
print("(0.5, 0.5)")
print()
print("Jarak ke solusi juga tidak semakin kecil menuju nol.")
print("Jaraknya tetap sekitar 0.7071 untuk titik (0,1) dan (1,0).")

print("\nKesimpulan:")
print("Metode Gauss-Seidel TIDAK KONVERGEN untuk sistem dengan slope 1 dan -1.")
print("Iterasi mengalami osilasi, yaitu hanya bolak-balik antara dua titik.")
print()
print("Jawaban akhir:")
print("Gauss-Seidel tidak konvergen karena hasil iterasi berosilasi.")