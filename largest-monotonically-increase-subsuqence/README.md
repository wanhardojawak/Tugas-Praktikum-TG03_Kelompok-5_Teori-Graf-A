# Longest Increasing Subsequence (LIS)

Tugas Praktikum Teori Graf, Teknik Informatika ITS

**Kelompok:** 5

**Kelas:** Teori Graf (A)

**Anggota:**
- Anang Ardhiansyah - 5025251118
- Made Joshua Ama Ede - 5025251150
- Wanhardo Jawak - 5025251155

---

## 1. Permasalahan

### 1.1 Deskripsi masalah

Diberikan deret bilangan bulat `A = [a0, a1, ..., a(n-1)]`. Program mencari
**Longest Increasing Subsequence (LIS)**, yaitu subsekuens dengan jumlah elemen
terbesar yang memenuhi dua syarat:

1. Urutan relatif elemen sama seperti pada deret asal, tetapi elemen yang tidak
   dipilih boleh dilewati.
2. Nilai elemen naik secara **ketat**: setiap elemen setelahnya harus lebih
   besar, bukan sama dengan elemen sebelumnya.

Contoh: dari `[10, 9, 2, 5, 3, 7, 101, 18]`, salah satu LIS adalah
`[2, 3, 7, 18]` dengan panjang 4. Ini bukan *subarray* berurutan karena angka
`5` dan `101` dilewati, tetapi urutan elemen yang dipilih tetap mengikuti
deret asal.

### 1.2 Pemodelan dalam teori graf

Setiap posisi pada deret dapat dipandang sebagai simpul. Buat sisi berarah dari
posisi `i` ke posisi `j` jika `i < j` dan `A[i] < A[j]`. Arah sisi selalu menuju
indeks yang lebih besar, sehingga graf tersebut tidak memiliki siklus (DAG).

Setiap lintasan pada graf ini mewakili subsekuens naik yang valid. Karena itu,
mencari LIS setara dengan mencari lintasan terpanjang berdasarkan jumlah simpul.
Implementasi program tidak membangun graf secara eksplisit; pemodelan ini
menjelaskan hubungan masalah dengan teori graf, sedangkan algoritma yang dipakai
mencari jawaban lebih efisien dengan pencarian biner.

## 2. Algoritma yang digunakan

Program menggunakan pendekatan *patience sorting* dengan pencarian biner.
Untuk setiap panjang `k`, program menyimpan nilai ujung sekecil mungkin dari
subsekuens naik sepanjang `k` yang sudah ditemukan. Ujung yang lebih kecil
memberi peluang lebih besar untuk diperpanjang oleh angka-angka berikutnya.

### 2.1 Langkah algoritma

1. Siapkan `tail_values` untuk nilai ujung terbaik setiap panjang subsekuens,
   `tail_indices` untuk posisi nilai ujung itu di deret, dan
   `previous_indices` untuk melacak pendahulu tiap posisi.
2. Proses setiap angka dari kiri ke kanan. `bisect_left` mencari posisi pertama
   pada `tail_values` yang nilainya lebih besar atau sama dengan angka saat ini.
3. Jika tidak ada posisi tersebut, angka memperpanjang subsekuens terpanjang
   sejauh satu elemen, sehingga ditambahkan ke akhir kedua daftar `tail`.
   Jika posisi ditemukan, angka menggantikan ujung di posisi itu karena ujung
   yang lebih kecil atau sama lebih baik untuk kemungkinan perpanjangan.
4. Sebelum memperbarui ujung, simpan indeks ujung pada panjang satu tingkat lebih
   pendek ke `previous_indices`. Tautan ini menyimpan informasi untuk menyusun
   kembali jawaban, karena `tail_values` sendiri hanya menyimpan ujung terbaik,
   bukan seluruh subsekuens.
5. Setelah semua angka diproses, ikuti tautan pendahulu mundur dari ujung
   subsekuens terpanjang, kemudian balik hasilnya.

Penggunaan `bisect_left` membuat subsekuens **naik ketat**: nilai duplikat
menggantikan kandidat ujung pada panjang yang sama, bukan menambah panjang LIS.
Jika ada beberapa LIS dengan panjang sama, program mengembalikan salah satunya.

### 2.2 Contoh proses

Untuk deret `[10, 9, 2, 5, 3, 7, 101, 18]`, isi `tail_values` setelah setiap
angka diproses adalah:

| Angka yang diproses | `tail_values` setelah pembaruan |
|---:|:---|
| 10 | `[10]` |
| 9 | `[9]` |
| 2 | `[2]` |
| 5 | `[2, 5]` |
| 3 | `[2, 3]` |
| 7 | `[2, 3, 7]` |
| 101 | `[2, 3, 7, 101]` |
| 18 | `[2, 3, 7, 18]` |

Panjang daftar terakhir adalah 4, yaitu panjang LIS. Program lalu memakai
`previous_indices` untuk merekonstruksi nilai `2 -> 3 -> 7 -> 18`. Perlu
dibedakan bahwa daftar `tail_values` pada setiap langkah adalah ringkasan ujung
terbaik; secara umum daftar itu tidak selalu menjadi jawaban akhir tanpa proses
rekonstruksi.

### 2.3 Kompleksitas

Untuk setiap dari `n` angka, program melakukan satu pencarian biner yang
memerlukan `O(log n)` waktu. Total kompleksitas waktu adalah **O(n log n)**.
Daftar ujung dan tautan pendahulu menyimpan paling banyak `n` elemen, sehingga
kompleksitas ruang adalah **O(n)**.

## 3. Implementasi program

Kode program berada di [main.py](./main.py), sedangkan kasus uji otomatis ada di
[test_main.py](./test_main.py).

### 3.1 Fungsi inti

Fungsi `longest_increasing_subsequence(numbers)` menerima urutan bilangan bulat
dan mengembalikan satu LIS dalam bentuk `list[int]`. Fungsi ini juga dapat
dipanggil dari program Python lain. Untuk urutan kosong, fungsi mengembalikan
daftar kosong.

### 3.2 Antarmuka terminal dan validasi

Fungsi `main()` menangani argumen terminal atau membaca deret dari standard
input. Argumen yang bukan bilangan bulat akan ditolak oleh `argparse`; jika
masukan melalui standard input mengandung nilai non-integer atau kosong,
program menampilkan pesan kesalahan. Masukan angka dipisahkan dengan spasi.

## 4. Tabel pengujian

Pengujian berikut dijalankan pada implementasi saat ini:

| No. | Masukan / skenario | Hasil yang diperiksa | Hasil aktual |
|---:|:---|:---|:---|
| 1 | `10 9 2 5 3 7 101 18` | Panjang 4 dan subsekuens valid | Lulus: `2 3 7 18` |
| 2 | `2 2 2` | Duplikat tidak memperpanjang LIS ketat | Lulus: panjang 1, `2` |
| 3 | `-4 -2 -3 0` | Nilai negatif, panjang maksimum 3 | Lulus: `-4 -3 0` |
| 4 | `3 2 1` | Deret menurun, panjang 1 | Lulus: `1` |
| 5 | Deret contoh melalui *pipe* | Pembacaan standard input | Lulus: panjang 4, `2 3 7 18` |
| 6 | Pemanggilan fungsi dengan `[]` | Kasus tepi urutan kosong | Lulus: `[]` |
| 7 | `python -m unittest -v` | Seluruh tes otomatis | Lulus: 5 tes |

Contoh keluaran aktual untuk pengujian pertama:

```text
Panjang subsekuens naik terpanjang: 4
Subsekuens: 2 3 7 18
```

Saat `python -m unittest -v` dijalankan, tes antarmuka juga menampilkan keluaran
program secara langsung di terminal. Contoh hasil:

```text
Ran 5 tests
OK

Contoh output program saat tes:
Panjang subsekuens naik terpanjang: 4
Subsekuens: 2 3 7 18
```

Tes memeriksa panjang, sifat naik ketat, urutan relatif terhadap masukan,
penanganan duplikat, deret menurun, angka negatif, dan urutan kosong. Jika
terdapat beberapa jawaban yang sama-sama terpanjang, keluaran dapat berupa LIS
lain yang valid.

## 5. Cara menjalankan program

### 5.1 Persyaratan

- Python **3.9 atau lebih baru**.
- Tidak ada dependensi eksternal; program menggunakan pustaka standar Python.

Periksa versi Python:

```powershell
python --version
```

Di Windows, jika perintah `python` tidak tersedia, gunakan peluncur `py`
(misalnya `py --version` dan `py main.py ...`).

### 5.2 Menjalankan dengan argumen

Buka PowerShell atau Command Prompt pada folder repo dan jalankan:

```powershell
python main.py 10 9 2 5 3 7 101 18
```

Keluaran:

```text
Panjang subsekuens naik terpanjang: 4
Subsekuens: 2 3 7 18
```

### 5.3 Menjalankan dengan input interaktif

Jalankan program tanpa argumen:

```powershell
python main.py
```

Saat diminta, ketik angka yang dipisahkan spasi lalu tekan Enter:

```text
Masukkan deret bilangan bulat yang dipisahkan spasi:
10 9 2 5 3 7 101 18
```

### 5.4 Menjalankan dengan pipe

```powershell
echo 10 9 2 5 3 7 101 18 | python main.py
```

Cara ini berguna untuk membaca deret dari perintah atau berkas lain.

### 5.5 Menjalankan tes

Dari folder repo, jalankan:

```powershell
python -m unittest -v
```

Tes berjalan tanpa menginstal paket tambahan.

## 6. Menggunakan fungsi sebagai modul

Contoh pemakaian dari berkas Python lain:

```python
from main import longest_increasing_subsequence

hasil = longest_increasing_subsequence([4, 1, 3, 2, 5])
print(hasil)  # [1, 2, 5]
```

Fungsi mengembalikan nilai, sehingga pemanggil dapat mengolah atau menampilkan
hasilnya sesuai kebutuhan.
