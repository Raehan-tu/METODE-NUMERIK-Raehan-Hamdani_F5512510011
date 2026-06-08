"""

SOAL 11.28
Selesaikan sistem pentadiagonal:

[ 8  -2  -1   0   0 ] [x1]   [5]
[-2   9  -4  -1   0 ] [x2] = [2]
[-1  -3   7  -1  -2 ] [x3]   [0]
[ 0  -4  -2  12  -5 ] [x4]   [1]
[ 0   0  -7  -3  15 ] [x5]   [5]

Tujuan:
Mencari x1 sampai x5.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("SOAL 11.28")
print("Karena ruas kanan sama dengan jumlah baris jika semua x = 1,")
print("coba x1=x2=x3=x4=x5=1.")
print()

x = [1, 1, 1, 1, 1]
A = [
    [8, -2, -1, 0, 0],
    [-2, 9, -4, -1, 0],
    [-1, -3, 7, -1, -2],
    [0, -4, -2, 12, -5],
    [0, 0, -7, -3, 15]
]
b = [5, 2, 0, 1, 5]

print("Cek setiap baris:")
for i in range(5):
    hasil = sum(A[i][j] * x[j] for j in range(5))
    print(f"Baris {i+1}: hasil = {hasil}, ruas kanan = {b[i]}")

print()
print("Semua baris sesuai, maka jawaban:")
for i in range(5):
    print(f"x{i+1} = 1")
