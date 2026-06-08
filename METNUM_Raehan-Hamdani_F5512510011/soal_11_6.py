"""

SOAL 11.6
Lakukan Cholesky Decomposition secara manual:

[ 8  20  15 ] [x1]   [ 50 ]
[20  80  50 ] [x2] = [250 ]
[15  50  60 ] [x3]   [100 ]

Tujuan:
Mencari x1, x2, x3.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import math

def cholesky(A):
    n = len(A)
    L = [[0.0]*n for _ in range(n)]
    for i in range(n):
        for j in range(i+1):
            jumlah = sum(L[i][k]*L[j][k] for k in range(j))
            if i == j:
                L[i][j] = math.sqrt(A[i][i] - jumlah)
            else:
                L[i][j] = (A[i][j] - jumlah) / L[j][j]
    return L

def forward_substitution(L, b):
    n = len(b)
    y = [0.0]*n
    for i in range(n):
        y[i] = (b[i] - sum(L[i][j]*y[j] for j in range(i))) / L[i][i]
    return y

def backward_substitution(U, y):
    n = len(y)
    x = [0.0]*n
    for i in range(n-1, -1, -1):
        x[i] = (y[i] - sum(U[i][j]*x[j] for j in range(i+1, n))) / U[i][i]
    return x

def transpose(M):
    return [list(row) for row in zip(*M)]

print("SOAL 11.6")
A = [
    [8, 20, 15],
    [20, 80, 50],
    [15, 50, 60]
]
b = [50, 250, 100]

print("Langkah 1: Cholesky, A = L L^T")
L = cholesky(A)
for row in L:
    print([round(v, 4) for v in row])

print()
print("Langkah 2: Selesaikan Ly = b")
y = forward_substitution(L, b)
print([round(v, 6) for v in y])

print()
print("Langkah 3: Selesaikan L^T x = y")
x = backward_substitution(transpose(L), y)

print()
print("Jawaban akhir:")
print(f"x1 = {x[0]:.6f}")
print(f"x2 = {x[1]:.6f}")
print(f"x3 = {x[2]:.6f}")
