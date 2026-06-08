"""

SOAL 11.27
Diberikan persamaan diferensial:

0 = D d2c/dx2 - U dc/dx - kc

D = 2
U = 1
k = 0.2
c(0) = 80
c(10) = 20
Delta x = 2

Ubah menjadi sistem persamaan aljabar dan selesaikan.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def solve_linear(A, b):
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

print("SOAL 11.27")
print("Gunakan beda hingga pusat:")
print("d2c/dx2 ≈ (c(i+1) - 2c(i) + c(i-1))/dx^2")
print("dc/dx ≈ (c(i+1) - c(i-1))/(2dx)")
print()

print("Dengan D=2, U=1, k=0.2, dx=2:")
print("0.75c(i-1) - 1.2c(i) + 0.25c(i+1) = 0")
print()

print("Titik diketahui: c(0)=80 dan c(10)=20")
print("Titik yang dicari: c(2), c(4), c(6), c(8)")
print()

A = [
    [-1.2, 0.25, 0, 0],
    [0.75, -1.2, 0.25, 0],
    [0, 0.75, -1.2, 0.25],
    [0, 0, 0.75, -1.2]
]
b = [-60, 0, 0, -5]

print("Sistem aljabar:")
print("-1.2c1 + 0.25c2 = -60")
print("0.75c1 - 1.2c2 + 0.25c3 = 0")
print("0.75c2 - 1.2c3 + 0.25c4 = 0")
print("0.75c3 - 1.2c4 = -5")
print()

sol = solve_linear(A, b)

print("Jawaban:")
print("c(0)  = 80")
print(f"c(2)  = {sol[0]:.6f}")
print(f"c(4)  = {sol[1]:.6f}")
print(f"c(6)  = {sol[2]:.6f}")
print(f"c(8)  = {sol[3]:.6f}")
print("c(10) = 20")
