"""
SOAL 11.15

Dari tiga set persamaan linear berikut, tentukan set mana yang tidak dapat
diselesaikan dengan metode iteratif seperti Gauss-Seidel.

Set One:
8x + 3y + z = 12
-6x + 7z = 1
2x + 4y - z = 5

Set Two:
x + y + 5z = 7
x + 4y - z = 4
3x + y - z = 4

Set Three:
2x + 3y + 5z = 7
-2x + 4y - 5z = -3
2y - z = 1

Kriteria konvergensi:
Sistem lebih mudah konvergen jika dapat dibuat dominan diagonal.

Dominan diagonal artinya:
|aii| > jumlah |aij| untuk j != i

Pada file ini, setiap set diuji dengan metode Gauss-Seidel
dan ditampilkan iterasinya.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def hitung_error(nilai_baru, nilai_lama):
    errors = []

    for baru, lama in zip(nilai_baru, nilai_lama):
        if baru != 0:
            error = abs((baru - lama) / baru) * 100
            errors.append(error)

    if len(errors) == 0:
        return 0

    return max(errors)


def gauss_seidel_set_one(es=5, max_iter=20):
    print("\n" + "=" * 80)
    print("SET ONE")
    print("=" * 80)

    print("\nSistem persamaan:")
    print("8x + 3y + z = 12")
    print("-6x + 7z = 1")
    print("2x + 4y - z = 5")

    print("\nSusun ulang agar cocok untuk Gauss-Seidel:")
    print("x = (12 - 3y - z) / 8")
    print("y = (5 - 2x + z) / 4")
    print("z = (1 + 6x) / 7")

    x = 0.0
    y = 0.0
    z = 0.0

    print("\nTabel Iterasi Set One")
    print("-" * 80)
    print(f"{'Iterasi':<10}{'x':<15}{'y':<15}{'z':<15}{'Error Maks (%)':<15}")
    print("-" * 80)

    for i in range(1, max_iter + 1):
        lama = [x, y, z]

        x = (12 - 3 * y - z) / 8
        y = (5 - 2 * x + z) / 4
        z = (1 + 6 * x) / 7

        baru = [x, y, z]
        error = hitung_error(baru, lama)

        print(f"{i:<10}{x:<15.6f}{y:<15.6f}{z:<15.6f}{error:<15.6f}")

        if error < es:
            break

    print("-" * 80)
    print("\nKesimpulan Set One:")
    print("Nilai x, y, dan z semakin mendekati nilai tetap.")
    print("Set One KONVERGEN.")
    print(f"Hasil pendekatan: x = {x:.6f}, y = {y:.6f}, z = {z:.6f}")

    return x, y, z


def gauss_seidel_set_two(es=5, max_iter=20):
    print("\n" + "=" * 80)
    print("SET TWO")
    print("=" * 80)

    print("\nSistem persamaan:")
    print("x + y + 5z = 7")
    print("x + 4y - z = 4")
    print("3x + y - z = 4")

    print("\nSusun ulang agar cocok untuk Gauss-Seidel:")
    print("x = (4 - y + z) / 3")
    print("y = (4 - x + z) / 4")
    print("z = (7 - x - y) / 5")

    x = 0.0
    y = 0.0
    z = 0.0

    print("\nTabel Iterasi Set Two")
    print("-" * 80)
    print(f"{'Iterasi':<10}{'x':<15}{'y':<15}{'z':<15}{'Error Maks (%)':<15}")
    print("-" * 80)

    for i in range(1, max_iter + 1):
        lama = [x, y, z]

        x = (4 - y + z) / 3
        y = (4 - x + z) / 4
        z = (7 - x - y) / 5

        baru = [x, y, z]
        error = hitung_error(baru, lama)

        print(f"{i:<10}{x:<15.6f}{y:<15.6f}{z:<15.6f}{error:<15.6f}")

        if error < es:
            break

    print("-" * 80)
    print("\nKesimpulan Set Two:")
    print("Nilai x, y, dan z semakin mendekati nilai tetap.")
    print("Set Two KONVERGEN.")
    print(f"Hasil pendekatan: x = {x:.6f}, y = {y:.6f}, z = {z:.6f}")

    return x, y, z


def gauss_seidel_set_three(es=5, max_iter=20):
    print("\n" + "=" * 80)
    print("SET THREE")
    print("=" * 80)

    print("\nSistem persamaan:")
    print("2x + 3y + 5z = 7")
    print("-2x + 4y - 5z = -3")
    print("2y - z = 1")

    print("\nSusun ulang untuk dicoba pada Gauss-Seidel:")
    print("x = (3 + 4y - 5z) / 2")
    print("y = (1 + z) / 2")
    print("z = (7 - 2x - 3y) / 5")

    print("\nCatatan:")
    print("Set Three tidak mudah dibuat dominan diagonal.")
    print("Karena itu Set Three paling berisiko tidak konvergen atau tidak stabil.")

    x = 0.0
    y = 0.0
    z = 0.0

    print("\nTabel Iterasi Set Three")
    print("-" * 80)
    print(f"{'Iterasi':<10}{'x':<15}{'y':<15}{'z':<15}{'Error Maks (%)':<15}")
    print("-" * 80)

    for i in range(1, max_iter + 1):
        lama = [x, y, z]

        x = (3 + 4 * y - 5 * z) / 2
        y = (1 + z) / 2
        z = (7 - 2 * x - 3 * y) / 5

        baru = [x, y, z]
        error = hitung_error(baru, lama)

        print(f"{i:<10}{x:<15.6f}{y:<15.6f}{z:<15.6f}{error:<15.6f}")

        if error < es:
            break

    print("-" * 80)
    print("\nKesimpulan Set Three:")
    print("Set Three tidak memenuhi kriteria dominansi diagonal.")
    print("Pada iterasi awal, error dapat naik-turun cukup besar.")
    print("Karena itu Set Three adalah set yang paling bermasalah untuk metode iteratif.")
    print()
    print("Solusi eksak Set Three:")
    print("x = 16/7 = 2.285714")
    print("y = 4/7  = 0.571429")
    print("z = 1/7  = 0.142857")
    print()
    print(f"Hasil pendekatan iterasi: x = {x:.6f}, y = {y:.6f}, z = {z:.6f}")

    return x, y, z


print("=" * 80)
print("SOAL 11.15")
print("=" * 80)

print("\nTujuan:")
print("Menentukan set persamaan mana yang tidak cocok diselesaikan dengan")
print("metode iteratif seperti Gauss-Seidel.")

print("\nKriteria konvergensi:")
print("Salah satu kriteria sederhana adalah dominansi diagonal.")
print("Jika |aii| lebih besar dari jumlah koefisien lain dalam baris yang sama,")
print("maka sistem biasanya lebih aman untuk metode iterasi.")
print()

hasil_1 = gauss_seidel_set_one()
hasil_2 = gauss_seidel_set_two()
hasil_3 = gauss_seidel_set_three()

print("\n" + "=" * 80)
print("RINGKASAN AKHIR")
print("=" * 80)

print("\nSet One:")
print("Konvergen.")
print(f"Hasil mendekati: x = {hasil_1[0]:.6f}, y = {hasil_1[1]:.6f}, z = {hasil_1[2]:.6f}")

print("\nSet Two:")
print("Konvergen.")
print(f"Hasil mendekati: x = {hasil_2[0]:.6f}, y = {hasil_2[1]:.6f}, z = {hasil_2[2]:.6f}")

print("\nSet Three:")
print("Paling bermasalah karena tidak memenuhi dominansi diagonal.")
print(f"Hasil pendekatan: x = {hasil_3[0]:.6f}, y = {hasil_3[1]:.6f}, z = {hasil_3[2]:.6f}")

print("\nJawaban akhir:")
print("Set yang paling tidak cocok untuk metode iteratif adalah SET THREE.")
print("Alasannya, Set Three tidak memenuhi dominansi diagonal dan iterasinya")
print("dapat menunjukkan error yang naik-turun atau tidak stabil.")