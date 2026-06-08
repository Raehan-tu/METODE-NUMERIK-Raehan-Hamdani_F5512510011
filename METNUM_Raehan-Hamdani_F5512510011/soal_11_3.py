"""
SOAL 11.3
Gunakan Thomas Algorithm untuk menyelesaikan sistem tridiagonal:

[ 2.01475  -0.020875   0          0       ] [T1]   [4.175 ]
[-0.020875  2.01475  -0.020875   0       ] [T2] = [0     ]
[ 0        -0.020875  2.01475  -0.020875 ] [T3]   [0     ]
[ 0         0        -0.020875  2.01475  ] [T4]   [2.0875]

Tujuan:
Mencari T1, T2, T3, T4.
"""
print("Raehan Hamdani")
print("F5512510011")
print("Teknik Informatika A")
print("Angkatan 2025")
print()

def thomas_algorithm(a, b, c, d):
    n = len(d)
    cp = [0.0] * n
    dp = [0.0] * n
    x = [0.0] * n

    print("Eliminasi maju:")
    cp[0] = c[0] / b[0]
    dp[0] = d[0] / b[0]
    print(f"c'1 = {cp[0]:.6f}")
    print(f"d'1 = {dp[0]:.6f}")

    for i in range(1, n):
        penyebut = b[i] - a[i] * cp[i-1]
        if i < n - 1:
            cp[i] = c[i] / penyebut
        dp[i] = (d[i] - a[i] * dp[i-1]) / penyebut
        print(f"Baris {i+1}: penyebut = {penyebut:.6f}, c' = {cp[i]:.6f}, d' = {dp[i]:.6f}")

    print()
    print("Substitusi mundur:")
    x[-1] = dp[-1]
    print(f"T{n} = {x[-1]:.6f}")

    for i in range(n-2, -1, -1):
        x[i] = dp[i] - cp[i] * x[i+1]
        print(f"T{i+1} = d'{i+1} - c'{i+1}T{i+2} = {x[i]:.6f}")

    return x

print("SOAL 11.3")
print("Diketahui sistem tridiagonal 4 variabel.")
print()

a = [0.0, -0.020875, -0.020875, -0.020875]
b = [2.01475, 2.01475, 2.01475, 2.01475]
c = [-0.020875, -0.020875, -0.020875, 0.0]
d = [4.175, 0.0, 0.0, 2.0875]

hasil = thomas_algorithm(a, b, c, d)

print()
print("Jawaban akhir:")
for i, nilai in enumerate(hasil, start=1):
    print(f"T{i} = {nilai:.6f}")
