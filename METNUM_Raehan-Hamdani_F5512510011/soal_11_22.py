"""

SOAL 11.22
Tulis sistem persamaan berikut dalam bentuk matriks, lalu cari solusi,
transpose, dan invers matriks koefisien.

50 = 5x3 - 7x2
4x2 + 7x3 + 30 = 0
x1 - 7x3 = 40 - 3x2 + 5x1
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def gauss_jordan_solve(A, b):
    n = len(b)
    aug = [[float(A[i][j]) for j in range(n)] + [float(b[i])] for i in range(n)]

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot_row] = aug[pivot_row], aug[col]

        pivot = aug[col][col]
        for j in range(n+1):
            aug[col][j] /= pivot

        for i in range(n):
            if i != col:
                factor = aug[i][col]
                for j in range(n+1):
                    aug[i][j] -= factor * aug[col][j]

    return [aug[i][-1] for i in range(n)]

def inverse(A):
    n = len(A)
    aug = []
    for i in range(n):
        ident = [0.0]*n
        ident[i] = 1.0
        aug.append([float(v) for v in A[i]] + ident)

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot_row] = aug[pivot_row], aug[col]
        pivot = aug[col][col]
        for j in range(2*n):
            aug[col][j] /= pivot
        for i in range(n):
            if i != col:
                factor = aug[i][col]
                for j in range(2*n):
                    aug[i][j] -= factor * aug[col][j]
    return [row[n:] for row in aug]

def transpose(M):
    return [list(row) for row in zip(*M)]

print("SOAL 11.22")
print("Ubah ke bentuk standar:")
print("0x1 - 7x2 + 5x3 = 50")
print("0x1 + 4x2 + 7x3 = -30")
print("-4x1 + 3x2 - 7x3 = 40")
print()

A = [
    [0, -7, 5],
    [0, 4, 7],
    [-4, 3, -7]
]
b = [50, -30, 40]

print("Matriks A:")
for row in A:
    print(row)
print("Vektor b:", b)
print()

x = gauss_jordan_solve(A, b)
print("Solusi:")
print(f"x1 = {x[0]:.6f}")
print(f"x2 = {x[1]:.6f}")
print(f"x3 = {x[2]:.6f}")
print()

print("Transpose A:")
for row in transpose(A):
    print(row)
print()

print("Invers A:")
for row in inverse(A):
    print([round(v, 6) for v in row])
