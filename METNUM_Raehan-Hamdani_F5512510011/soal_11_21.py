"""
SOAL 11.21

Diberikan sebuah matriks persegi A.
Tulis satu baris perintah MATLAB untuk membuat matriks baru Aug
yang terdiri dari matriks A yang digabung dengan matriks identitas I.

Bentuk yang diminta:

Aug = [A | I]

Dalam MATLAB, jawabannya adalah:

Aug = [A eye(size(A))]

File Python ini dibuat untuk menjelaskan maksud soal tersebut
dengan contoh angka, karena Python tidak menggunakan perintah MATLAB.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

print("=" * 70)
print("SOAL 11.21")
print("=" * 70)

print("\nBunyi soal:")
print("Diberikan matriks persegi A.")
print("Tulis satu baris perintah MATLAB untuk membuat matriks Aug")
print("yang terdiri dari A digabung dengan matriks identitas I.")
print()

print("Bentuk yang diminta:")
print("Aug = [A | I]")
print()

print("=" * 70)
print("PENJELASAN")
print("=" * 70)

print("\nAugmented matrix adalah matriks gabungan.")
print("Pada soal ini, matriks A digabung dengan matriks identitas I")
print("di sebelah kanan.")
print()

print("Jika A berukuran 2 x 2, maka I juga harus berukuran 2 x 2.")
print("Jika A berukuran 3 x 3, maka I juga harus berukuran 3 x 3.")
print()

print("Dalam MATLAB:")
print("eye(size(A)) digunakan untuk membuat matriks identitas")
print("yang ukurannya sama dengan matriks A.")
print()

print("Jadi perintah MATLAB-nya adalah:")
print("Aug = [A eye(size(A))]")
print()

print("=" * 70)
print("CONTOH ANGKA")
print("=" * 70)

A = [
    [2, 1],
    [3, 4]
]

print("\nMisalkan matriks A adalah:")
for row in A:
    print(row)

print("\nKarena A berukuran 2 x 2, maka matriks identitas I adalah:")

I = [
    [1, 0],
    [0, 1]
]

for row in I:
    print(row)

print("\nSekarang gabungkan A dan I secara horizontal.")
print("Bagian kiri adalah A, bagian kanan adalah I.")
print()

Aug = []

for i in range(len(A)):
    baris_gabungan = A[i] + I[i]
    Aug.append(baris_gabungan)

print("Matriks Aug = [A | I] adalah:")
for row in Aug:
    print(row)

print()
print("Dalam bentuk matriks:")
print("[ 2  1 | 1  0 ]")
print("[ 3  4 | 0  1 ]")

print("\nJika garis pemisah dihilangkan, maka:")
print("[ 2  1  1  0 ]")
print("[ 3  4  0  1 ]")

print()
print("=" * 70)
print("CEK UKURAN")
print("=" * 70)

jumlah_baris_A = len(A)
jumlah_kolom_A = len(A[0])

jumlah_baris_Aug = len(Aug)
jumlah_kolom_Aug = len(Aug[0])

print(f"Ukuran A   = {jumlah_baris_A} x {jumlah_kolom_A}")
print(f"Ukuran I   = {len(I)} x {len(I[0])}")
print(f"Ukuran Aug = {jumlah_baris_Aug} x {jumlah_kolom_Aug}")

print("\nKarena A berukuran 2 x 2 dan I berukuran 2 x 2,")
print("maka Aug berukuran 2 x 4.")
print()

print("=" * 70)
print("JAWABAN AKHIR")
print("=" * 70)

print("\nSatu baris perintah MATLAB yang benar adalah:")
print("Aug = [A eye(size(A))]")

print("\nArtinya:")
print("A digabung dengan matriks identitas yang ukurannya sama dengan A.")
print()

print("Kesimpulan:")
print("Perintah tersebut membuat augmented matrix [A | I].")