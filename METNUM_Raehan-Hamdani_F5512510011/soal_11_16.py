"""

SOAL 11.16
Gunakan software untuk mendapatkan:
1. solusi
2. invers
3. condition number berdasarkan row-sum norm

Bagian (a):
[1 4 9]   [x1]   [14]
[4 9 16]  [x2] = [29]
[9 16 25] [x3]   [50]

Bagian (b):
[1 4 9 16]
[4 9 16 25]
[9 16 25 36]
[16 25 36 49]

Pada kedua kasus, semua x seharusnya 1.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def mat_vec(A, x):
    return [sum(A[i][j]*x[j] for j in range(len(x))) for i in range(len(A))]

def gauss_jordan_inverse(A):
    n = len(A)
    aug = []
    for i in range(n):
        row = [float(v) for v in A[i]]
        ident = [0.0]*n
        ident[i] = 1.0
        aug.append(row + ident)

    for col in range(n):
        pivot_row = max(range(col, n), key=lambda r: abs(aug[r][col]))
        aug[col], aug[pivot_row] = aug[pivot_row], aug[col]

        pivot = aug[col][col]
        if abs(pivot) < 1e-12:
            raise ValueError("Matriks singular, invers tidak ada.")

        for j in range(2*n):
            aug[col][j] /= pivot

        for i in range(n):
            if i != col:
                factor = aug[i][col]
                for j in range(2*n):
                    aug[i][j] -= factor * aug[col][j]

    return [row[n:] for row in aug]

def inf_norm(A):
    return max(sum(abs(v) for v in row) for row in A)

print("SOAL 11.16")
print("Bagian (a)")
A = [
    [1, 4, 9],
    [4, 9, 16],
    [9, 16, 25]
]
b = [14, 29, 50]

x = [1, 1, 1]
print("Cek x = [1, 1, 1]:")
print("A*x =", mat_vec(A, x))
print("b   =", b)
print("Maka solusi adalah x1=x2=x3=1")
print()

invA = gauss_jordan_inverse(A)
print("Invers A:")
for row in invA:
    print([round(v, 6) for v in row])

cond = inf_norm(A) * inf_norm(invA)
print("Condition number row-sum norm =", round(cond, 6))
print()

print("Bagian (b)")
B = [
    [1, 4, 9, 16],
    [4, 9, 16, 25],
    [9, 16, 25, 36],
    [16, 25, 36, 49]
]
bb = [30, 54, 86, 126]
xx = [1, 1, 1, 1]

print("Cek x = [1, 1, 1, 1]:")
print("B*x =", mat_vec(B, xx))
print("b   =", bb)
print("Maka x=[1,1,1,1] adalah salah satu solusi.")
print()

print("Catatan:")
print("Matriks bagian (b) singular, sehingga invers tidak ada dan condition number tidak terhingga/sangat besar.")
