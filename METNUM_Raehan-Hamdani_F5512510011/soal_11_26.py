"""

SOAL 11.26
Buat program untuk metode Gauss-Seidel.
Uji dengan sistem pada soal 11.11.

Rumus umum:
xi = (bi - jumlah aij*xj untuk j != i) / aii
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def gauss_seidel(A, b, es=5, max_iter=100):
    n = len(b)
    x = [0.0]*n

    for iterasi in range(1, max_iter+1):
        x_lama = x[:]
        error_maks = 0

        for i in range(n):
            jumlah = 0
            for j in range(n):
                if j != i:
                    jumlah += A[i][j] * x[j]

            x[i] = (b[i] - jumlah) / A[i][i]

            if x[i] != 0:
                error = abs((x[i] - x_lama[i]) / x[i]) * 100
                error_maks = max(error_maks, error)

        print(f"Iterasi {iterasi}: x = {[round(v, 6) for v in x]}, error maks = {error_maks:.6f}%")

        if error_maks < es:
            break

    return x, iterasi

print("SOAL 11.26")
print("Program Gauss-Seidel")
print()

A = [
    [10, 2, -1],
    [-3, -6, 2],
    [1, 1, 5]
]
b = [27, -61.5, -21.5]

hasil, jumlah_iterasi = gauss_seidel(A, b, es=5)

print()
print("Hasil akhir:")
for i, nilai in enumerate(hasil, start=1):
    print(f"x{i} = {nilai:.6f}")
print("Jumlah iterasi:", jumlah_iterasi)
