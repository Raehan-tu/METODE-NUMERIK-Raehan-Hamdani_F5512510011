"""

SOAL 11.8
Gunakan metode Gauss-Seidel untuk sistem pada 11.1 dengan:
es = 5%
overrelaxation lambda = 1.2

Sistem:
0.8x1 - 0.4x2 = 41
-0.4x1 + 0.8x2 - 0.4x3 = 25
-0.4x2 + 0.8x3 = 105
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.8")
print("Rumus iterasi tanpa relaksasi:")
print("x1 = 51.25 + 0.5x2")
print("x2 = 31.25 + 0.5x1 + 0.5x3")
print("x3 = 131.25 + 0.5x2")
print()

lam = 1.2
es = 5.0
x1 = x2 = x3 = 0.0

print("Rumus relaksasi:")
print("x_baru = lambda*x_GS + (1-lambda)*x_lama")
print(f"lambda = {lam}")
print()

for it in range(1, 100):
    old = [x1, x2, x3]

    gs1 = 51.25 + 0.5*x2
    x1 = lam*gs1 + (1-lam)*x1

    gs2 = 31.25 + 0.5*x1 + 0.5*x3
    x2 = lam*gs2 + (1-lam)*x2

    gs3 = 131.25 + 0.5*x2
    x3 = lam*gs3 + (1-lam)*x3

    new = [x1, x2, x3]
    errors = []
    for n, o in zip(new, old):
        if n != 0:
            errors.append(abs((n-o)/n)*100)
    err = max(errors)

    print(f"Iterasi {it}: x1={x1:.6f}, x2={x2:.6f}, x3={x3:.6f}, error maks={err:.6f}%")

    if err < es:
        break

print()
print("Jawaban pendekatan saat error < 5%:")
print(f"x1 = {x1:.6f}")
print(f"x2 = {x2:.6f}")
print(f"x3 = {x3:.6f}")
print()
print("Solusi eksak dari 11.1:")
print("x1 = 173.75, x2 = 245, x3 = 253.75")
