# README Penyelesaian Soal Metode Numerik Bab 11

## Identitas

Nama: Raehan Hamdani  
NIM: F5512510011  
Kelas: Teknik Informatika A  
Angkatan: 2025  

---

## Deskripsi

README ini berisi penjelasan singkat mengenai konsep pengerjaan setiap soal Metode Numerik Bab 11. Setiap soal dijelaskan secara terpisah agar mudah dipahami dan tidak terlihat menumpuk dalam satu paragraf panjang.

Pembahasan mencakup beberapa metode numerik, seperti penyelesaian sistem persamaan linear, metode Gauss-Seidel, metode Jacobi, Thomas Algorithm, Cholesky Decomposition, invers matriks, condition number, dan pendekatan beda hingga.

---

# Daftar Pembahasan Soal

---

## Soal 11.1

Pada soal ini dibahas penyelesaian sistem persamaan linear dengan tiga variabel, yaitu x1, x2, dan x3. Sistem persamaan yang diberikan berbentuk tridiagonal, yaitu matriks koefisien hanya memiliki nilai pada diagonal utama, diagonal atas, dan diagonal bawah.

Konsep penyelesaiannya dilakukan dengan menyusun ulang persamaan agar setiap variabel dapat dihitung secara bertahap. Salah satu variabel dinyatakan dalam bentuk variabel lain, kemudian dilakukan substitusi sampai diperoleh nilai x1, x2, dan x3.

Soal ini juga berkaitan dengan konsep metode Gauss-Seidel, karena penyelesaian sistem linear dapat dilakukan dengan memperbarui nilai variabel secara berulang sampai hasilnya mendekati solusi sebenarnya.

---

## Soal 11.2

Soal ini membahas pencarian invers matriks menggunakan konsep unit vector. Invers matriks dapat dicari dengan menyelesaikan sistem persamaan AX = I, di mana A adalah matriks koefisien dan I adalah matriks identitas.

Setiap kolom dari invers matriks diperoleh dengan menyelesaikan sistem A x = e, dengan e merupakan vektor satuan. Artinya, proses mencari invers dilakukan dengan menyelesaikan beberapa sistem persamaan linear.

Metode yang digunakan adalah Gauss-Jordan. Matriks A digabung dengan matriks identitas, lalu dilakukan operasi baris elementer sampai sisi kiri menjadi matriks identitas. Jika sisi kiri sudah menjadi identitas, maka sisi kanan merupakan invers dari matriks A.

---

## Soal 11.3

Soal ini menggunakan Thomas Algorithm untuk menyelesaikan sistem persamaan linear tridiagonal dengan empat variabel, yaitu T1, T2, T3, dan T4.

Thomas Algorithm adalah metode khusus untuk sistem tridiagonal. Metode ini lebih efisien dibandingkan eliminasi Gauss biasa karena hanya memproses tiga diagonal utama, yaitu diagonal bawah, diagonal utama, dan diagonal atas.

Langkah penyelesaiannya terdiri dari dua tahap. Tahap pertama adalah eliminasi maju untuk mengubah koefisien agar sistem menjadi lebih sederhana. Tahap kedua adalah substitusi mundur untuk mencari nilai variabel dari bagian akhir menuju awal.

---

## Soal 11.4

Soal ini membahas validasi hasil Cholesky Decomposition. Cholesky Decomposition digunakan untuk memecah matriks simetris positif definit menjadi bentuk A = L Lᵀ.

Konsep utama pada soal ini adalah membuktikan bahwa hasil dekomposisi benar. Caranya adalah dengan mengalikan matriks L dengan transpose-nya, yaitu Lᵀ.

Jika hasil perkalian L Lᵀ sama dengan matriks A awal, maka dekomposisi Cholesky dinyatakan benar. Jadi soal ini lebih berfokus pada pembuktian dan pengecekan hasil dekomposisi.

---

## Soal 11.5

Soal ini menyelesaikan sistem persamaan linear menggunakan Cholesky Decomposition. Matriks koefisien yang digunakan bersifat simetris, sehingga dapat dipecah menjadi bentuk A = L Lᵀ.

Setelah matriks A diuraikan menjadi L dan Lᵀ, sistem AX = b tidak langsung diselesaikan sekaligus. Sistem tersebut diubah menjadi dua tahap, yaitu Ly = b dan Lᵀx = y.

Tahap pertama diselesaikan menggunakan forward substitution untuk mencari nilai y. Tahap kedua diselesaikan menggunakan backward substitution untuk mendapatkan nilai akhir dari variabel yang dicari.

---

## Soal 11.6

Soal ini juga menggunakan Cholesky Decomposition untuk menyelesaikan sistem persamaan linear. Tujuan dari soal ini adalah mencari nilai x1, x2, dan x3.

Langkah awalnya adalah memastikan matriks dapat didekomposisi menggunakan Cholesky, yaitu matriks harus simetris dan memenuhi syarat positif definit. Setelah itu, matriks A dipecah menjadi L Lᵀ.

Setelah matriks L diperoleh, dilakukan penyelesaian bertahap. Pertama, menyelesaikan Ly = b. Kedua, menyelesaikan Lᵀx = y. Dari proses tersebut diperoleh nilai x1, x2, dan x3.

---

## Soal 11.7

Soal ini membahas Cholesky Decomposition pada matriks diagonal. Matriks diagonal adalah matriks yang hanya memiliki elemen pada diagonal utama, sedangkan elemen lain bernilai nol.

Karena bentuk matriks sangat sederhana, proses Cholesky juga menjadi lebih mudah. Nilai diagonal pada matriks L cukup diperoleh dari akar kuadrat nilai diagonal pada matriks A.

Misalnya jika diagonal matriks A berisi 9, 25, dan 4, maka diagonal matriks L adalah 3, 5, dan 2. Jika L dikalikan dengan Lᵀ, hasilnya akan kembali menjadi matriks A.

---

## Soal 11.8

Soal ini menyelesaikan sistem persamaan linear menggunakan metode Gauss-Seidel dengan overrelaxation. Faktor relaksasi yang digunakan adalah lambda = 1.2, dengan batas error sebesar 5%.

Metode Gauss-Seidel bekerja dengan memperbarui nilai variabel secara langsung pada setiap iterasi. Nilai terbaru dari suatu variabel langsung digunakan untuk menghitung variabel berikutnya.

Karena menggunakan overrelaxation, nilai hasil iterasi tidak langsung dipakai sepenuhnya. Nilai baru dikombinasikan dengan nilai lama menggunakan faktor lambda. Tujuannya adalah mempercepat proses konvergensi menuju solusi.

---

## Soal 11.9

Soal ini menggunakan metode Gauss-Seidel untuk menyelesaikan sistem persamaan linear dengan tiga variabel, yaitu c1, c2, dan c3. Iterasi dilakukan sampai percent relative error lebih kecil dari 5%.

Langkah pertama adalah mengubah setiap persamaan menjadi bentuk eksplisit. Artinya, c1 dinyatakan dalam c2 dan c3, c2 dinyatakan dalam c1 dan c3, serta c3 dinyatakan dalam c1 dan c2.

Setelah rumus iterasi diperoleh, perhitungan dimulai dari nilai awal nol. Pada setiap iterasi, nilai terbaru langsung digunakan untuk menghitung variabel selanjutnya. Iterasi berhenti ketika error maksimum sudah lebih kecil dari batas toleransi.

---

## Soal 11.10

Soal ini menyelesaikan sistem yang sama seperti soal 11.9, tetapi menggunakan metode Jacobi Iteration. Metode Jacobi berbeda dengan Gauss-Seidel dalam cara menggunakan nilai variabel saat iterasi.

Pada metode Jacobi, semua nilai baru dihitung menggunakan nilai lama dari iterasi sebelumnya. Jadi nilai c1 baru, c2 baru, dan c3 baru tidak langsung saling memengaruhi dalam iterasi yang sama.

Metode Jacobi biasanya lebih mudah dipahami, tetapi sering membutuhkan iterasi lebih banyak dibandingkan Gauss-Seidel. Proses dilakukan sampai nilai error memenuhi batas toleransi yang ditentukan.

---

## Soal 11.11

Soal ini menggunakan metode Gauss-Seidel untuk menyelesaikan sistem persamaan linear dengan variabel x1, x2, dan x3. Batas error yang digunakan adalah percent relative error kurang dari 5%.

Setiap persamaan diubah terlebih dahulu menjadi bentuk iterasi. Nilai x1 dihitung dari persamaan pertama, x2 dari persamaan kedua, dan x3 dari persamaan ketiga.

Proses iterasi dimulai dari tebakan awal x1 = 0, x2 = 0, dan x3 = 0. Pada setiap iterasi, nilai variabel diperbarui secara langsung. Jika error maksimum sudah lebih kecil dari 5%, maka proses iterasi dihentikan.

---

## Soal 11.12

Soal ini membandingkan metode Gauss-Seidel tanpa relaksasi dan metode Gauss-Seidel dengan relaksasi lambda = 0.95. Sistem persamaan disusun ulang terlebih dahulu agar lebih stabil saat dilakukan iterasi.

Pada bagian pertama, perhitungan dilakukan menggunakan Gauss-Seidel biasa. Nilai setiap variabel diperbarui langsung berdasarkan nilai terbaru yang sudah diperoleh.

Pada bagian kedua, digunakan relaksasi dengan lambda = 0.95. Relaksasi ini bertujuan untuk mengontrol perubahan nilai pada setiap iterasi agar proses perhitungan lebih stabil. Hasil dari kedua cara tersebut kemudian dapat dibandingkan.

---

## Soal 11.13

Soal ini juga membahas metode Gauss-Seidel dengan dua kondisi, yaitu tanpa relaksasi dan dengan relaksasi lambda = 1.2.

Pada metode tanpa relaksasi, nilai hasil iterasi langsung digunakan sebagai nilai baru. Sedangkan pada metode dengan relaksasi, nilai baru dikombinasikan dengan nilai lama menggunakan faktor lambda.

Nilai lambda = 1.2 termasuk overrelaxation karena lebih besar dari 1. Tujuannya adalah mempercepat proses menuju solusi. Namun, jika nilai lambda tidak cocok, iterasi dapat menjadi tidak stabil.

---

## Soal 11.14

Soal ini membahas konsep grafik dari metode Gauss-Seidel. Kasus yang dibahas adalah ketika dua garis memiliki kemiringan 1 dan -1.

Secara konsep, metode Gauss-Seidel dapat dilihat sebagai proses bergerak dari satu garis ke garis lain menuju titik potong. Namun, jika kemiringan garis menyebabkan proses iterasi saling memantul, maka iterasi dapat mengalami osilasi.

Kesimpulan dari soal ini adalah metode Gauss-Seidel tidak selalu konvergen. Pada kondisi tertentu, iterasi dapat bergerak bolak-balik dan tidak mendekati solusi secara stabil.

---

## Soal 11.15

Soal ini membahas pemilihan sistem persamaan linear yang cocok atau tidak cocok diselesaikan menggunakan metode iteratif seperti Gauss-Seidel.

Kriteria utama yang digunakan adalah dominansi diagonal. Suatu sistem lebih aman diselesaikan dengan metode iteratif jika nilai mutlak koefisien diagonal utama lebih besar daripada jumlah nilai mutlak koefisien lain pada baris yang sama.

Jika suatu sistem tidak memiliki dominansi diagonal dan tidak dapat disusun ulang menjadi dominan diagonal, maka metode iteratif berisiko tidak konvergen. Berdasarkan analisis, sistem yang tidak memenuhi syarat tersebut menjadi kurang cocok untuk metode Gauss-Seidel.

---

## Soal 11.16

Soal ini menggunakan bantuan program untuk mencari solusi sistem persamaan linear, invers matriks, dan condition number berdasarkan row-sum norm.

Pada bagian pertama, sistem berukuran 3 x 3 diselesaikan untuk memperoleh nilai variabel. Hasil solusi dapat dicek dengan mengalikan matriks A dengan vektor x. Jika hasilnya sama dengan vektor b, maka solusi benar.

Setelah itu, invers matriks dihitung menggunakan metode Gauss-Jordan. Condition number dihitung dari perkalian norma matriks A dengan norma invers A. Jika matriks tidak memiliki invers atau singular, maka condition number dianggap sangat besar atau tidak terhingga.

---

## Soal 11.17

Soal ini membahas penyelesaian sistem persamaan nonlinear dua variabel, yaitu x dan y. Tujuannya adalah mencari pasangan nilai x dan y yang memenuhi dua persamaan sekaligus.

Langkah penyelesaiannya dilakukan dengan menyusun salah satu persamaan agar y dapat dinyatakan dalam bentuk x. Setelah itu, bentuk y tersebut disubstitusikan ke persamaan lainnya.

Hasil substitusi menghasilkan persamaan dengan satu variabel saja, yaitu x. Setelah nilai x ditemukan, nilai tersebut dimasukkan kembali ke persamaan y untuk memperoleh pasangan solusi lengkap.

---

## Soal 11.18

Soal ini membahas sistem persamaan linear dalam konteks produksi perusahaan. Produk yang dihitung adalah transistor, resistor, dan computer chip. Setiap produk membutuhkan bahan copper, zinc, dan glass dalam jumlah tertentu.

Langkah pertama adalah membentuk sistem persamaan berdasarkan kebutuhan bahan dan jumlah persediaan. Variabel yang digunakan adalah T untuk transistor, R untuk resistor, dan C untuk computer chip.

Setelah sistem terbentuk, persamaan diselesaikan dengan metode aljabar atau eliminasi. Hasil akhirnya menunjukkan jumlah masing-masing produk yang dapat dibuat sesuai dengan persediaan bahan yang tersedia.

---

## Soal 11.19

Soal ini membahas spectral condition number dari matriks Hilbert berukuran 10 x 10. Matriks Hilbert dikenal sebagai matriks yang sangat sensitif terhadap perubahan kecil pada data.

Condition number digunakan untuk mengukur tingkat sensitivitas suatu sistem linear. Semakin besar condition number, semakin besar kemungkinan kesalahan kecil pada input menghasilkan kesalahan besar pada output.

Pada soal ini, condition number matriks Hilbert sangat besar. Hal ini menunjukkan bahwa sistem yang menggunakan matriks Hilbert memiliki risiko kehilangan banyak digit presisi dalam proses perhitungan numerik.

---

## Soal 11.20

Soal ini membahas condition number dari matriks Vandermonde. Matriks Vandermonde dibentuk dari beberapa nilai x, kemudian setiap baris atau kolomnya mengikuti pola pangkat, seperti 1, x, x², x³, dan seterusnya.

Matriks Vandermonde dapat memiliki condition number yang besar, terutama jika nilai-nilai x menyebabkan kolom matriks menjadi hampir saling bergantung.

Condition number digunakan untuk memperkirakan jumlah digit presisi yang dapat hilang dalam perhitungan. Semakin besar condition number, semakin tidak stabil sistem tersebut terhadap kesalahan pembulatan.

---

## Soal 11.21

Soal ini membahas cara membuat matriks augmented di MATLAB. Matriks augmented adalah gabungan antara matriks A dan matriks identitas I.

Jika A adalah matriks persegi, maka matriks identitas dengan ukuran yang sama dapat dibuat menggunakan perintah eye(size(A)).

Perintah MATLAB yang digunakan adalah:

Aug = [A eye(size(A))]

Artinya, matriks A digabung secara horizontal dengan matriks identitas. Bentuk ini sering digunakan dalam proses mencari invers matriks menggunakan metode Gauss-Jordan.

---

## Soal 11.22

Soal ini meminta sistem persamaan diubah ke bentuk matriks, kemudian dicari solusi, transpose, dan invers dari matriks koefisien.

Langkah pertama adalah mengubah semua persamaan ke bentuk standar, yaitu semua variabel berada di ruas kiri dan konstanta berada di ruas kanan. Setelah itu, koefisien dari setiap variabel disusun menjadi matriks A, sedangkan konstanta disusun menjadi vektor b.

Solusi sistem dicari menggunakan metode Gauss-Jordan. Selain itu, program juga menampilkan transpose matriks A dengan menukar baris menjadi kolom. Invers matriks A dihitung menggunakan operasi baris elementer.

---

## Soal 11.23

Soal ini membahas jumlah operasi pada Thomas Algorithm dan membandingkannya dengan eliminasi Gauss.

Thomas Algorithm digunakan khusus untuk sistem tridiagonal. Karena hanya memproses diagonal bawah, diagonal utama, dan diagonal atas, jumlah operasi yang dibutuhkan jauh lebih sedikit dibandingkan metode umum.

Jumlah operasi Thomas Algorithm dapat diperkirakan dengan rumus 8n - 7. Kesimpulannya, Thomas Algorithm memiliki kompleksitas O(n), sedangkan eliminasi Gauss memiliki kompleksitas O(n³). Oleh karena itu, Thomas Algorithm jauh lebih efisien untuk sistem tridiagonal.

---

## Soal 11.24

Soal ini membuat program umum untuk menyelesaikan sistem tridiagonal menggunakan Thomas Algorithm. Program diuji menggunakan data dari soal sebelumnya.

Input yang digunakan terdiri dari diagonal bawah, diagonal utama, diagonal atas, dan vektor ruas kanan. Dengan cara ini, matriks tridiagonal tidak perlu ditulis secara penuh.

Program melakukan eliminasi maju untuk membentuk koefisien baru, kemudian dilanjutkan dengan substitusi mundur untuk mencari nilai variabel. Metode ini membuat penyelesaian sistem tridiagonal menjadi lebih cepat dan efisien.

---

## Soal 11.25

Soal ini membuat program untuk melakukan Cholesky Decomposition. Program diuji menggunakan matriks yang memenuhi syarat untuk didekomposisi.

Tujuan utama program adalah membentuk matriks L dari matriks A sehingga berlaku A = L Lᵀ. Elemen-elemen matriks L dihitung satu per satu menggunakan rumus Cholesky.

Setelah matriks L diperoleh, hasilnya dapat dicek dengan mengalikan L dengan transpose-nya. Jika hasil perkalian tersebut sama dengan matriks A awal, maka program Cholesky yang dibuat sudah benar.

---

## Soal 11.26

Soal ini membuat program umum untuk metode Gauss-Seidel. Program digunakan untuk menyelesaikan sistem persamaan linear secara iteratif.

Rumus umum metode Gauss-Seidel adalah:

xi = (bi - jumlah aij xj untuk j tidak sama dengan i) / aii

Program memulai iterasi dari nilai awal nol. Pada setiap iterasi, nilai variabel diperbarui satu per satu menggunakan nilai terbaru yang sudah tersedia. Error maksimum dihitung untuk menentukan apakah iterasi sudah memenuhi batas toleransi.

Jika error maksimum sudah lebih kecil dari nilai toleransi, proses dihentikan dan hasil akhir ditampilkan.

---

## Soal 11.27

Soal ini membahas penyelesaian persamaan diferensial menggunakan metode beda hingga atau finite difference. Persamaan diferensial yang diberikan melibatkan turunan pertama dan turunan kedua dari konsentrasi c terhadap x.

Langkah pertama adalah mengganti turunan kedua dengan pendekatan beda hingga pusat:

d²c/dx² ≈ (c(i+1) - 2c(i) + c(i-1)) / Δx²

Turunan pertama juga diganti dengan pendekatan beda hingga pusat:

dc/dx ≈ (c(i+1) - c(i-1)) / 2Δx

Setelah parameter dimasukkan, persamaan diferensial berubah menjadi sistem persamaan aljabar. Nilai batas digunakan untuk membentuk ruas kanan, kemudian sistem diselesaikan untuk mencari nilai konsentrasi pada titik-titik di antara batas.

---

## Soal 11.28

Soal ini menyelesaikan sistem persamaan linear berbentuk pentadiagonal. Matriks pentadiagonal memiliki elemen tidak nol pada diagonal utama, dua diagonal di sekitar diagonal utama, dan elemen lain bernilai nol.

Pada soal ini, penyelesaian dilakukan dengan memeriksa nilai variabel yang memenuhi sistem. Jika semua nilai variabel dimasukkan ke dalam persamaan dan menghasilkan ruas kanan yang sesuai, maka solusi tersebut benar.

Konsep utama soal ini adalah memahami struktur matriks pentadiagonal dan mengecek solusi dengan substitusi kembali ke sistem persamaan awal.

---

# Kesimpulan

Secara keseluruhan, soal 11.1 sampai 11.28 membahas berbagai konsep penting dalam Metode Numerik, khususnya penyelesaian sistem persamaan linear dan analisis matriks.

Materi yang dibahas meliputi:

- Sistem persamaan linear
- Matriks tridiagonal
- Matriks pentadiagonal
- Metode Gauss-Seidel
- Metode Jacobi
- Relaksasi iteratif
- Thomas Algorithm
- Cholesky Decomposition
- Gauss-Jordan
- Invers matriks
- Transpose matriks
- Condition number
- Sistem persamaan nonlinear
- Finite difference atau metode beda hingga

Setiap soal dibuat terpisah agar lebih mudah dipahami, dijalankan, dan dipelajari satu per satu.