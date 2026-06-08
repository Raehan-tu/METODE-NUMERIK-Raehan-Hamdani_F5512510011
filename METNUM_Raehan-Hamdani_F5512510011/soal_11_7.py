"""

SOAL 11.7
Hitung Cholesky Decomposition dari:

A =
[9   0   0]
[0  25   0]
[0   0   4]

Karena A adalah matriks diagonal, Cholesky-nya cukup akar diagonal.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.7")
print("Matriks A memiliki diagonal: 9, 25, 4")
print("Akar diagonal:")
print("sqrt(9) = 3")
print("sqrt(25) = 5")
print("sqrt(4) = 2")
print()

L = [
    [3, 0, 0],
    [0, 5, 0],
    [0, 0, 2]
]

print("Maka L adalah:")
for row in L:
    print(row)

print()
print("Karena L x L^T menghasilkan A kembali, maka hasil ini masuk akal.")
