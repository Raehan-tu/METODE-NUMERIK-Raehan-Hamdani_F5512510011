"""

SOAL 11.18
Perusahaan memproduksi transistor, resistor, dan computer chip.

Kebutuhan bahan:
Transistor: 4 copper, 1 zinc, 2 glass
Resistor:   3 copper, 3 zinc, 1 glass
Chip:       2 copper, 1 zinc, 3 glass

Persediaan:
Copper = 960
Zinc   = 510
Glass  = 610

Misalkan:
T = transistor
R = resistor
C = chip
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.18")
print("Sistem persamaan:")
print("4T + 3R + 2C = 960")
print("T + 3R + C = 510")
print("2T + R + 3C = 610")
print()

print("Dari persamaan kedua:")
print("T = 510 - 3R - C")
print()

print("Substitusi ke persamaan pertama:")
print("4(510 - 3R - C) + 3R + 2C = 960")
print("2040 - 12R - 4C + 3R + 2C = 960")
print("9R + 2C = 1080")
print()

print("Substitusi ke persamaan ketiga:")
print("2(510 - 3R - C) + R + 3C = 610")
print("1020 - 6R - 2C + R + 3C = 610")
print("C = 5R - 410")
print()

print("Masukkan C = 5R - 410 ke 9R + 2C = 1080:")
print("9R + 2(5R - 410) = 1080")
print("19R = 1900")
R = 100
C = 5*R - 410
T = 510 - 3*R - C

print(f"R = {R}")
print(f"C = 5({R}) - 410 = {C}")
print(f"T = 510 - 3({R}) - {C} = {T}")
print()

print("Jawaban:")
print(f"Transistor = {T}")
print(f"Resistor = {R}")
print(f"Computer chip = {C}")
