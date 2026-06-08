"""

SOAL 11.1
Selesaikan sistem tridiagonal berikut:

[ 0.8  -0.4   0  ] [x1]   [ 41 ]
[-0.4   0.8  -0.4] [x2] = [ 25 ]
[ 0    -0.4   0.8] [x3]   [105 ]

Tujuan:
Mencari nilai x1, x2, dan x3.

Metode:
Di sini digunakan penyelesaian aljabar langsung dan juga dicek dengan substitusi.
"""

print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.1")
print("Diketahui:")
print("0.8x1 - 0.4x2 = 41")
print("-0.4x1 + 0.8x2 - 0.4x3 = 25")
print("-0.4x2 + 0.8x3 = 105")
print()

print("Langkah 1: Sederhanakan persamaan dengan mengalikan 10, lalu membagi 2.")
print("4x1 - 2x2 = 205")
print("-2x1 + 4x2 - 2x3 = 125")
print("-2x2 + 4x3 = 525")
print()

print("Langkah 2: Dari persamaan pertama:")
print("4x1 - 2x2 = 205")
print("4x1 = 205 + 2x2")
print("x1 = 51.25 + 0.5x2")
print()

print("Langkah 3: Dari persamaan ketiga:")
print("-2x2 + 4x3 = 525")
print("4x3 = 525 + 2x2")
print("x3 = 131.25 + 0.5x2")
print()

print("Langkah 4: Substitusi x1 dan x3 ke persamaan kedua.")
print("-2(51.25 + 0.5x2) + 4x2 - 2(131.25 + 0.5x2) = 125")
print("-102.5 - x2 + 4x2 - 262.5 - x2 = 125")
print("2x2 - 365 = 125")
print("2x2 = 490")
print("x2 = 245")
print()

x2 = 245
x1 = 51.25 + 0.5 * x2
x3 = 131.25 + 0.5 * x2

print("Langkah 5: Hitung x1 dan x3.")
print(f"x1 = 51.25 + 0.5({x2}) = {x1}")
print(f"x3 = 131.25 + 0.5({x2}) = {x3}")
print()

print("Jawaban akhir:")
print(f"x1 = {x1}")
print(f"x2 = {x2}")
print(f"x3 = {x3}")
print()

print("Cek jawaban:")
print("Persamaan 1 =", 0.8*x1 - 0.4*x2)
print("Persamaan 2 =", -0.4*x1 + 0.8*x2 - 0.4*x3)
print("Persamaan 3 =", -0.4*x2 + 0.8*x3)
