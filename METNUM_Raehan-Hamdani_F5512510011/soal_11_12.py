"""

SOAL 11.12
Gunakan Gauss-Seidel:
a. tanpa relaksasi
b. dengan relaksasi lambda = 0.95
Toleransi es = 5%.

-3x1 + x2 + 12x3 = 50
6x1 - x2 - x3 = 3
6x1 + 9x2 + x3 = 40

Persamaan disusun ulang agar lebih stabil:
x1 = (3 + x2 + x3)/6
x2 = (40 - 6x1 - x3)/9
x3 = (50 + 3x1 - x2)/12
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

        gs1 = (3 + x2 + x3) / 6
        x1 = gs1 if lam is None else lam*gs1 + (1-lam)*x1

        gs2 = (40 - 6*x1 - x3) / 9
        x2 = gs2 if lam is None else lam*gs2 + (1-lam)*x2

        gs3 = (50 + 3*x1 - x2) / 12
        x3 = gs3 if lam is None else lam*gs3 + (1-lam)*x3

        new = [x1, x2, x3]
        errors = [abs((n-o)/n)*100 for n, o in zip(new, old) if n != 0]
        err = max(errors)

        print(f"Iterasi {it}: x1={x1:.6f}, x2={x2:.6f}, x3={x3:.6f}, error maks={err:.6f}%")
        if err < es:
            break
    print()
    return x1, x2, x3

print("SOAL 11.12")
print("a. Tanpa relaksasi")
iterate()

print("b. Dengan relaksasi lambda = 0.95")
iterate(0.95)

print("Solusi eksak:")
print("x1 = 1.697368, x2 = 2.828947, x3 = 4.355263")
