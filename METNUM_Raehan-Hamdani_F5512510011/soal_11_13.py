"""

SOAL 11.13
Gunakan Gauss-Seidel:
a. tanpa relaksasi
b. dengan relaksasi lambda = 1.2
Toleransi es = 5%.

2x1 - 6x2 - x3 = -38
-3x1 - x2 + 7x3 = -34
-8x1 + x2 - 2x3 = -20

Susun ulang:
x1 = (20 + x2 - 2x3)/8
x2 = (38 + 2x1 - x3)/6
x3 = (-34 + 3x1 + x2)/7
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def iterate(lam=None):
    es = 5.0
    x1 = x2 = x3 = 0.0
    print("Relaksasi:", "tanpa relaksasi" if lam is None else f"lambda = {lam}")
    for it in range(1, 100):
        old = [x1, x2, x3]

        gs1 = (20 + x2 - 2*x3) / 8
        x1 = gs1 if lam is None else lam*gs1 + (1-lam)*x1

        gs2 = (38 + 2*x1 - x3) / 6
        x2 = gs2 if lam is None else lam*gs2 + (1-lam)*x2

        gs3 = (-34 + 3*x1 + x2) / 7
        x3 = gs3 if lam is None else lam*gs3 + (1-lam)*x3

        new = [x1, x2, x3]
        errors = [abs((n-o)/n)*100 for n, o in zip(new, old) if n != 0]
        err = max(errors)

        print(f"Iterasi {it}: x1={x1:.6f}, x2={x2:.6f}, x3={x3:.6f}, error maks={err:.6f}%")
        if err < es:
            break
    print()
    return x1, x2, x3

print("SOAL 11.13")
print("a. Tanpa relaksasi")
iterate()

print("b. Dengan relaksasi lambda = 1.2")
iterate(1.2)

print("Solusi eksak:")
print("x1 = 4, x2 = 8, x3 = -2")
