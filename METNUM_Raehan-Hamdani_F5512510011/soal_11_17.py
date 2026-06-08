"""
SOAL 11.17
Diberikan:
f(x,y) = 4 - y - 2x^2
g(x,y) = 8 - y^2 - 4x

Cari pasangan x,y yang memenuhi f=0 dan g=0.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import math

print("SOAL 11.17")
print("Dari f(x,y)=0:")
print("4 - y - 2x^2 = 0")
print("y = 4 - 2x^2")
print()

print("Substitusi ke g(x,y)=0:")
print("8 - (4 - 2x^2)^2 - 4x = 0")
print("Hasil pemfaktoran:")
print("-4(x - 1)(x + 2)(x^2 - x - 1) = 0")
print()

roots = [
    1,
    -2,
    (1 + math.sqrt(5))/2,
    (1 - math.sqrt(5))/2
]

print("Nilai x yang diperoleh:")
for x in roots:
    y = 4 - 2*x*x
    print(f"x = {x:.6f}, y = {y:.6f}")

print()
print("Jawaban pasangan solusi:")
print("(1, 2)")
print("(-2, -4)")
print("(1.618034, -1.236068)")
print("(-0.618034, 3.236068)")
