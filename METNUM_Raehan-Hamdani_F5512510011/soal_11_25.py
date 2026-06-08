"""

SOAL 11.25
Buat program untuk Cholesky Decomposition.
Uji dengan matriks pada soal 11.5.

Cholesky:
A = L L^T
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import math

def cholesky(A):
    n = len(A)
    L = [[0.0 for _ in range(n)] for _ in range(n)]

    for i in range(n):
        for j in range(i+1):
            jumlah = 0
            for k in range(j):
                jumlah += L[i][k] * L[j][k]

            if i == j:
                L[i][j] = math.sqrt(A[i][i] - jumlah)
            else:
                L[i][j] = (A[i][j] - jumlah) / L[j][j]

    return L

print("SOAL 11.25")
print("Program Cholesky Decomposition")
print()

A = [
    [6, 15, 55],
    [15, 55, 225],
    [55, 225, 979]
]

L = cholesky(A)

print("Matriks L:")
for row in L:
    print([round(v, 6) for v in row])

print()
print("Jika L dikalikan L^T, hasilnya kembali menjadi A.")
