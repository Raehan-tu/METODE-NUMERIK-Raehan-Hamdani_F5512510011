"""

SOAL 11.24
Buat program untuk menyelesaikan sistem tridiagonal dengan Thomas Algorithm.
Uji menggunakan soal 11.1.

Input:
a = diagonal bawah
b = diagonal utama
c = diagonal atas
d = vektor ruas kanan
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def thomas_algorithm(a, b, c, d):
    n = len(d)
    cp = [0.0]*n
    dp = [0.0]*n
    x = [0.0]*n

    cp[0] = c[0] / b[0]
    dp[0] = d[0] / b[0]

    for i in range(1, n):
        penyebut = b[i] - a[i] * cp[i-1]
        if i < n-1:
            cp[i] = c[i] / penyebut
        dp[i] = (d[i] - a[i] * dp[i-1]) / penyebut

    x[n-1] = dp[n-1]

    for i in range(n-2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i+1]

    return x

print("SOAL 11.24")
print("Program Thomas Algorithm")
print()

a = [0, -0.4, -0.4]
b = [0.8, 0.8, 0.8]
c = [-0.4, -0.4, 0]
d = [41, 25, 105]

print("Uji menggunakan soal 11.1")
hasil = thomas_algorithm(a, b, c, d)

print("Hasil:")
for i, nilai in enumerate(hasil, start=1):
    print(f"x{i} = {nilai:.6f}")
