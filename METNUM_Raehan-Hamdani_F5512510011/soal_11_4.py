"""
SOAL 11.4
Konfirmasikan validitas Cholesky Decomposition dari Example 11.2 dengan
mengecek apakah hasil perkalian L dan L^T menghasilkan A.

Catatan:
Soal ini membutuhkan data L dari Example 11.2.
Karena data Example 11.2 tidak tersedia pada PDF, file ini menunjukkan cara pengecekan.

Prinsip:
Jika A = L L^T, maka Cholesky Decomposition benar.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def transpose(M):
    return [list(row) for row in zip(*M)]

def matmul(A, B):
    rows = len(A)
    cols = len(B[0])
    mid = len(B)
    return [[sum(A[i][k] * B[k][j] for k in range(mid)) for j in range(cols)] for i in range(rows)]

print("SOAL 11.4")
print("Tujuan: membuktikan Cholesky benar dengan menghitung L x L^T.")
print()

print("Misalnya digunakan contoh L dari soal 11.5:")
L = [
    [2.4494897428, 0.0, 0.0],
    [6.1237243569, 4.1833001327, 0.0],
    [22.4536559755, 20.9165006634, 6.1101009266]
]

LT = transpose(L)
A_hasil = matmul(L, LT)

print("L:")
for row in L:
    print([round(v, 4) for v in row])

print()
print("L^T:")
for row in LT:
    print([round(v, 4) for v in row])

print()
print("Hasil L x L^T:")
for row in A_hasil:
    print([round(v, 4) for v in row])

print()
print("Jika hasil L x L^T sama dengan matriks A awal, maka Cholesky valid.")
