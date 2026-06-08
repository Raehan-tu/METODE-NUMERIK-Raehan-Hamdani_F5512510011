"""

SOAL 11.11
Gunakan Gauss-Seidel sampai percent relative error < es = 5%.

10x1 + 2x2 - x3 = 27
-3x1 - 6x2 + 2x3 = -61.5
x1 + x2 + 5x3 = -21.5
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.11")
print("Rumus iterasi:")
print("x1 = (27 - 2x2 + x3)/10")
print("x2 = (61.5 - 3x1 + 2x3)/6")
print("x3 = (-21.5 - x1 - x2)/5")
print()

es = 5.0
x1 = x2 = x3 = 0.0

for it in range(1, 100):
    old = [x1, x2, x3]

    x1 = (27 - 2*x2 + x3) / 10
    x2 = (61.5 - 3*x1 + 2*x3) / 6
    x3 = (-21.5 - x1 - x2) / 5

    new = [x1, x2, x3]
    errors = [abs((n-o)/n)*100 for n, o in zip(new, old) if n != 0]
    err = max(errors)

    print(f"Iterasi {it}: x1={x1:.6f}, x2={x2:.6f}, x3={x3:.6f}, error maks={err:.6f}%")

    if err < es:
        break

print()
print("Jawaban akhir mendekati:")
print(f"x1 = {x1:.6f}")
print(f"x2 = {x2:.6f}")
print(f"x3 = {x3:.6f}")
print()
print("Solusi eksak: x1 = 0.5, x2 = 8, x3 = -6")
