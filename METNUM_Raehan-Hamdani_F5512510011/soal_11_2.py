"""
SOAL 11.2
Tentukan invers matriks untuk Example 11.1 berdasarkan LU Decomposition dan unit vector.

Catatan:
Soal asli merujuk ke Example 11.1, tetapi data Example 11.1 tidak ada pada PDF yang diberikan.
Maka di file ini ditunjukkan cara mencari invers menggunakan unit vector.
Sebagai contoh, digunakan matriks dari soal 11.1.

A =
[ 0.8  -0.4   0  ]
[-0.4   0.8  -0.4]
[ 0    -0.4   0.8]

Invers dicari dengan menyelesaikan:
A x1 = e1
A x2 = e2
A x3 = e3

Kolom x1, x2, x3 menjadi A^-1.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def gauss_jordan_inverse(A):
    n = len(A)
    aug = []
    for i in range(n):
        row = [float(v) for v in A[i]]
        identity = [0.0] * n
        identity[i] = 1.0
        aug.append(row + identity)

    for col in range(n):
        pivot = aug[col][col]
        if abs(pivot) < 1e-12:
            raise ValueError("Pivot nol, perlu pertukaran baris.")
        for j in range(2*n):
            aug[col][j] /= pivot

        for i in range(n):
            if i != col:
                factor = aug[i][col]
                for j in range(2*n):
                    aug[i][j] -= factor * aug[col][j]

    inv = [row[n:] for row in aug]
    return inv

print("SOAL 11.2")
print("Mencari invers matriks dengan unit vector.")
print()

A = [
    [0.8, -0.4, 0.0],
    [-0.4, 0.8, -0.4],
    [0.0, -0.4, 0.8]
]

print("Matriks contoh A yang digunakan:")
for row in A:
    print(row)
print()

print("Ide penyelesaian:")
print("1. Buat matriks identitas I.")
print("2. Selesaikan AX = I.")
print("3. Kolom-kolom solusi X adalah invers A.")
print()

inv = gauss_jordan_inverse(A)

print("Invers matriks A adalah:")
for row in inv:
    print([round(v, 6) for v in row])

print()
print("Jawaban:")
print("[[1.875, 1.25, 0.625],")
print(" [1.25, 2.5, 1.25],")
print(" [0.625, 1.25, 1.875]]")
