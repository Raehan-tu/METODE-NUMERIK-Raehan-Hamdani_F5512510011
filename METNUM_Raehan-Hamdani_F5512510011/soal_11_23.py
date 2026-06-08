"""
SOAL 11.23

Pada Sec. 9.2.1, jumlah operasi yang dibutuhkan untuk Gauss elimination
without partial pivoting sudah ditentukan.

Buat penentuan yang sama untuk Thomas Algorithm.
Kemudian buat plot jumlah operasi terhadap n, dari n = 2 sampai n = 20,
untuk kedua metode.

Tujuan:
Membandingkan jumlah operasi antara:
1. Thomas Algorithm
2. Eliminasi Gauss

Kesimpulan utama:
Thomas Algorithm jauh lebih efisien untuk sistem tridiagonal.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

import matplotlib.pyplot as plt


print("=" * 80)
print("SOAL 11.23")
print("=" * 80)

print("\nBunyi soal:")
print("Tentukan jumlah operasi untuk Thomas Algorithm.")
print("Kemudian bandingkan jumlah operasinya dengan eliminasi Gauss")
print("untuk n = 2 sampai n = 20.")
print()

print("=" * 80)
print("PENJELASAN KONSEP")
print("=" * 80)

print("\nThomas Algorithm digunakan untuk menyelesaikan sistem tridiagonal.")
print("Matriks tridiagonal adalah matriks yang hanya memiliki tiga diagonal utama:")
print("1. diagonal bawah")
print("2. diagonal utama")
print("3. diagonal atas")
print()
print("Karena banyak elemen bernilai nol, Thomas Algorithm tidak perlu")
print("menghitung semua elemen seperti eliminasi Gauss biasa.")
print()

print("Thomas Algorithm terdiri dari dua tahap:")
print("1. Eliminasi maju")
print("2. Substitusi mundur")
print()

print("=" * 80)
print("BAGIAN 1: JUMLAH OPERASI THOMAS ALGORITHM")
print("=" * 80)

print("\nA. Eliminasi maju")
print("Untuk i = 2 sampai n, dihitung:")
print("m_i = a_i / b_(i-1)")
print("b_i = b_i - m_i * c_(i-1)")
print("d_i = d_i - m_i * d_(i-1)")
print()

print("Hitung operasi setiap baris:")
print("m_i = a_i / b_(i-1)        -> 1 pembagian")
print("b_i = b_i - m_i*c_(i-1)   -> 1 perkalian + 1 pengurangan = 2 operasi")
print("d_i = d_i - m_i*d_(i-1)   -> 1 perkalian + 1 pengurangan = 2 operasi")
print()

print("Total operasi per baris:")
print("1 + 2 + 2 = 5 operasi")
print()

print("Karena dilakukan dari i = 2 sampai n, jumlah barisnya adalah n - 1.")
print("Maka operasi eliminasi maju:")
print("5(n - 1)")
print()

print("B. Substitusi mundur")
print("Pertama:")
print("x_n = d_n / b_n")
print("Operasi = 1 pembagian")
print()

print("Kemudian untuk i = n-1 sampai 1:")
print("x_i = (d_i - c_i*x_(i+1)) / b_i")
print()

print("Setiap baris membutuhkan:")
print("1 perkalian")
print("1 pengurangan")
print("1 pembagian")
print("Total = 3 operasi")
print()

print("Karena dilakukan sebanyak n - 1 kali, maka:")
print("Substitusi mundur = 1 + 3(n - 1)")
print()

print("Total operasi Thomas Algorithm:")
print("= 5(n - 1) + [1 + 3(n - 1)]")
print("= 5n - 5 + 1 + 3n - 3")
print("= 8n - 7")
print()

print("Jadi:")
print("Operasi Thomas Algorithm = 8n - 7")
print()

print("=" * 80)
print("BAGIAN 2: JUMLAH OPERASI ELIMINASI GAUSS")
print("=" * 80)

print("\nEliminasi Gauss biasa tidak memanfaatkan bentuk tridiagonal.")
print("Semua elemen dianggap perlu dihitung.")
print()

print("Rumus jumlah operasi eliminasi Gauss tanpa pivoting:")
print("Operasi Gauss = (4n^3 + 9n^2 - 7n) / 6")
print()

print("Yang penting:")
print("Thomas Algorithm berorde O(n)")
print("Eliminasi Gauss berorde O(n^3)")
print()

print("=" * 80)
print("BAGIAN 3: HITUNG UNTUK n = 2 SAMPAI n = 20")
print("=" * 80)


def operasi_thomas(n):
    """
    Menghitung jumlah operasi Thomas Algorithm.

    Rumus:
    Thomas = 8n - 7
    """
    return 8 * n - 7


def operasi_gauss(n):
    """
    Menghitung jumlah operasi eliminasi Gauss tanpa pivoting.

    Rumus:
    Gauss = (4n^3 + 9n^2 - 7n) / 6
    """
    return int((4 * n**3 + 9 * n**2 - 7 * n) / 6)


nilai_n = list(range(2, 21))
data_thomas = []
data_gauss = []

print()
print("-" * 80)
print(f"{'n':<8}{'Thomas Algorithm':<25}{'Eliminasi Gauss':<25}{'Selisih':<15}")
print("-" * 80)

for n in nilai_n:
    thomas = operasi_thomas(n)
    gauss = operasi_gauss(n)
    selisih = gauss - thomas

    data_thomas.append(thomas)
    data_gauss.append(gauss)

    print(f"{n:<8}{thomas:<25}{gauss:<25}{selisih:<15}")

print("-" * 80)

print("\nContoh analisis:")
print("Saat n = 2:")
print(f"Thomas = {operasi_thomas(2)} operasi")
print(f"Gauss  = {operasi_gauss(2)} operasi")
print("Jumlahnya masih sama.")
print()

print("Saat n = 10:")
print(f"Thomas = {operasi_thomas(10)} operasi")
print(f"Gauss  = {operasi_gauss(10)} operasi")
print("Eliminasi Gauss sudah jauh lebih besar.")
print()

print("Saat n = 20:")
print(f"Thomas = {operasi_thomas(20)} operasi")
print(f"Gauss  = {operasi_gauss(20)} operasi")
print("Perbedaannya menjadi sangat besar.")
print()

print("=" * 80)
print("BAGIAN 4: MEMBUAT GRAFIK")
print("=" * 80)

plt.figure(figsize=(10, 6))
plt.plot(nilai_n, data_thomas, marker="o", label="Thomas Algorithm")
plt.plot(nilai_n, data_gauss, marker="s", label="Eliminasi Gauss")

plt.title("Perbandingan Jumlah Operasi: Thomas Algorithm vs Eliminasi Gauss")
plt.xlabel("Ukuran Matriks (n)")
plt.ylabel("Jumlah Operasi")
plt.xticks(nilai_n)
plt.grid(True)
plt.legend()
plt.tight_layout()

nama_file_grafik = "grafik_soal_11_23.png"
plt.savefig(nama_file_grafik, dpi=300)

print("\nGrafik berhasil dibuat dan disimpan sebagai:")
print(nama_file_grafik)

print("\nCatatan:")
print("Jika kamu menjalankan file ini di VS Code, grafik juga akan ditampilkan.")
plt.show()

print("=" * 80)
print("KESIMPULAN")
print("=" * 80)

print("\nDari hasil perhitungan dan grafik:")
print("1. Thomas Algorithm memiliki jumlah operasi:")
print("   8n - 7")
print()
print("2. Eliminasi Gauss memiliki jumlah operasi:")
print("   (4n^3 + 9n^2 - 7n) / 6")
print()
print("3. Thomas Algorithm berorde O(n).")
print("4. Eliminasi Gauss berorde O(n^3).")
print()
print("Artinya, semakin besar nilai n, eliminasi Gauss membutuhkan")
print("operasi yang jauh lebih banyak dibanding Thomas Algorithm.")
print()

print("Jawaban akhir:")
print("Thomas Algorithm jauh lebih efisien daripada eliminasi Gauss")
print("untuk menyelesaikan sistem tridiagonal.")