"""

SOAL 11.19
Gunakan MATLAB atau Mathcad untuk menentukan spectral condition number
dari matriks Hilbert 10 dimensi.

Perkirakan berapa digit presisi yang hilang:
digit hilang = log10(condition number)

Condition number Hilbert 10 kira-kira:
1.6025 x 10^13
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import math

print("SOAL 11.19")
kappa = 1.6025e13

print(f"Condition number Hilbert 10 kira-kira = {kappa:.4e}")
digit_hilang = math.log10(kappa)
print("Digit presisi yang hilang = log10(kappa)")
print(f"= log10({kappa:.4e})")
print(f"= {digit_hilang:.4f}")
print()

print("Jadi kira-kira hilang 13 digit presisi.")
print("Jika ruas kanan dibuat dari jumlah koefisien setiap baris, solusi ideal adalah semua x = 1.")
print("Namun karena Hilbert matrix sangat ill-conditioned, hasil software dapat sedikit meleset.")
