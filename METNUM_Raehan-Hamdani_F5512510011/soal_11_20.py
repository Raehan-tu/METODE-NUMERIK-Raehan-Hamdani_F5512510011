"""

SOAL 11.20
Ulangi soal 11.19, tetapi untuk matriks Vandermonde 6 dimensi
dengan nilai:
x1=4, x2=2, x3=7, x4=10, x5=3, x6=5.

Condition number kira-kira:
1.4492 x 10^7
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import math

print("SOAL 11.20")
nilai_x = [4, 2, 7, 10, 3, 5]

print("Matriks Vandermonde dibentuk dari:")
print(nilai_x)
print("Baris umumnya: [1, x, x^2, x^3, x^4, x^5]")
print()

kappa = 1.4492e7
digit_hilang = math.log10(kappa)

print(f"Condition number kira-kira = {kappa:.4e}")
print("Digit presisi yang hilang = log10(kappa)")
print(f"= {digit_hilang:.4f}")
print()

print("Jadi kira-kira hilang 7 digit presisi.")
print("Solusi ideal pada soal adalah semua x = 1.")
