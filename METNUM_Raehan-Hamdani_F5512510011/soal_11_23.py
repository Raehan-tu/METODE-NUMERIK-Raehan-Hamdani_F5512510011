"""
Raehan Hamdani
F5512510011
Teknik Informatika A
Angkatan 2025

SOAL 11.23
Tentukan jumlah operasi untuk Thomas Algorithm.
Buat data operasi terhadap n dari 2 sampai 20 dan bandingkan dengan eliminasi Gauss.

Thomas Algorithm untuk tridiagonal memiliki jumlah operasi kira-kira:
8n - 7

Eliminasi Gauss umum berorde O(n^3).
"""

print("SOAL 11.23")
print("Jumlah operasi Thomas Algorithm = 8n - 7")
print()

print("Tabel operasi:")
print("n\tThomas")
for n in range(2, 21):
    operasi = 8*n - 7
    print(f"{n}\t{operasi}")

print()
print("Kesimpulan:")
print("Thomas Algorithm berorde O(n), sedangkan eliminasi Gauss berorde O(n^3).")
print("Jadi Thomas Algorithm jauh lebih efisien untuk matriks tridiagonal.")
