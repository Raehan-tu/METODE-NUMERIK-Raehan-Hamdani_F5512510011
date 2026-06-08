"""

SOAL 11.5
Selesaikan sistem simetris berikut dengan Cholesky Decomposition:

[ 6   15   55 ] [a0]   [152.6 ]
[15   55  225 ] [a1] = [585.6 ]
[55  225  979 ] [a2]   [2488.8]

Tujuan:
Mencari a0, a1, dan a2.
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
        jumlah = sum(L[i][j]*y[j] for j in range(i))
        y[i] = (b[i] - jumlah) / L[i][i]
    return y

def backward_substitution(U, y):
    n = len(y)
    x = [0.0]*n
    for i in range(n-1, -1, -1):
        jumlah = sum(U[i][j]*x[j] for j in range(i+1, n))
        x[i] = (y[i] - jumlah) / U[i][i]
    return x

def transpose(M):
    return [list(row) for row in zip(*M)]

print("SOAL 11.5")
A = [
    [6, 15, 55],
    [15, 55, 225],
    [55, 225, 979]
]
b = [152.6, 585.6, 2488.8]

print("Langkah 1: Pecah A menjadi L L^T.")
L = cholesky(A)
for row in L:
    print([round(v, 4) for v in row])

print()
print("Langkah 2: Selesaikan Ly = b.")
y = forward_substitution(L, b)
print([round(v, 6) for v in y])

print()
print("Langkah 3: Selesaikan L^T a = y.")
LT = transpose(L)
a = backward_substitution(LT, y)

print()
print("Jawaban akhir:")
print(f"a0 = {a[0]:.6f}")
print(f"a1 = {a[1]:.6f}")
print(f"a2 = {a[2]:.6f}")
