"""

SOAL 11.9
Selesaikan dengan Gauss-Seidel sampai es = 5%:

15c1 - 3c2 - c3 = 3800
-3c1 + 18c2 - 6c3 = 1200
-4c1 - c2 + 12c3 = 2350
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.9")
print("Rumus iterasi:")
print("c1 = (3800 + 3c2 + c3)/15")
print("c2 = (1200 + 3c1 + 6c3)/18")
print("c3 = (2350 + 4c1 + c2)/12")
print()

es = 5.0
c1 = c2 = c3 = 0.0

for it in range(1, 100):
    old = [c1, c2, c3]

    c1 = (3800 + 3*c2 + c3) / 15
    c2 = (1200 + 3*c1 + 6*c3) / 18
    c3 = (2350 + 4*c1 + c2) / 12

    new = [c1, c2, c3]
    errors = [abs((n-o)/n)*100 for n, o in zip(new, old) if n != 0]
    err = max(errors)

    print(f"Iterasi {it}: c1={c1:.6f}, c2={c2:.6f}, c3={c3:.6f}, error maks={err:.6f}%")

    if err < es:
        break

print()
print("Jawaban pendekatan saat error < 5%:")
print(f"c1 = {c1:.6f}")
print(f"c2 = {c2:.6f}")
print(f"c3 = {c3:.6f}")
print()
print("Solusi eksak mendekati:")
print("c1 = 320.2073, c2 = 227.2021, c3 = 321.5026")
