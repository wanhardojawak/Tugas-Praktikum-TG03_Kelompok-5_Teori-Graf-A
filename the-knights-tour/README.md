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

### Unit Test
- Testing Data

  <img width="548" height="102" alt="image" src="https://github.com/user-attachments/assets/f9ed5175-b02e-4d55-baf1-e5af04af2f9f" />

- Output

  <img width="758" height="182" alt="image" src="https://github.com/user-attachments/assets/1694f40d-e782-456f-bd41-acd3930d8e62" />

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



# The Knight's Tour 8 x 8

Tugas Praktikum Teori Graf, Teknik Informatika ITS.

Kelompok : 5 <br>
Kelas    : Teori Graf (A)

Anggota:
- Anang Ardhiansyah - 5025251118
- Made Joshua Ama Ede - 5025251150
- Wanhardo Jawak - 5025251155

---

## 1. Permasalahan

### 1.1 Deskripsi Masalah

Sebuah bidak kuda diletakkan pada sebarang kotak di papan catur 8 x 8 yang berisi 64 kotak. Kuda tersebut harus berjalan dengan gerakan khas kuda untuk mengunjungi seluruh 64 kotak, dan setiap kotak hanya boleh dikunjungi tepat satu kali.

Gerakan kuda berbentuk huruf L, yaitu dua kotak ke satu arah horizontal atau vertikal, lalu satu kotak tegak lurus terhadap arah tersebut. Dari satu kotak, kuda memiliki paling banyak 8 kemungkinan langkah. Kotak di dekat tepi papan punya lebih sedikit kemungkinan langkah, dan kotak sudut hanya punya 2.

Bentuk perjalanan yang diinginkan ada dua. Pertama, Open Tour, yaitu kuda boleh mengakhiri perjalanan di sebarang kotak. Kedua, Closed Tour, yaitu kuda harus mengakhiri perjalanan di sebuah attacking square, yaitu kotak yang berjarak satu langkah kuda dari kotak awal. Dengan kata lain, dari kotak terakhir kuda bisa menyerang kotak awal sehingga rutenya dapat ditutup menjadi siklus.

Program yang dibuat harus menerima kotak awal dari pengguna, mencari rute sesuai mode yang dipilih, dan menampilkan rute perjalanannya.

### 1.2 Pemodelan dalam Teori Graf

Masalah ini dapat dimodelkan sebagai graf. Setiap kotak papan menjadi satu simpul sehingga ada 64 simpul, dan dua simpul dihubungkan oleh sebuah sisi bila kuda dapat berpindah dari kotak yang satu ke kotak yang lain dalam satu langkah. Graf yang terbentuk disebut knight's graph.

Dengan pemodelan ini, Open Tour sama dengan mencari lintasan Hamilton, yaitu lintasan yang melewati setiap simpul tepat satu kali. Closed Tour sama dengan mencari sirkuit Hamilton, yaitu lintasan Hamilton yang simpul terakhirnya bertetangga dengan simpul awal sehingga membentuk siklus. Masalah ini berkaitan erat dengan materi Traversal pada mata kuliah, dan juga dengan masalah Travelling Salesman yang mencari sirkuit Hamilton dengan bobot minimum. Masalah semacam ini belum punya algoritma penyelesaian yang baku, sehingga biasanya didekati dengan pencarian dan heuristik. Kesulitannya terletak pada ruang pencarian yang sangat besar, karena pada setiap langkah kuda punya sampai 8 pilihan sedangkan perjalanan terdiri dari 63 langkah. Mencoba semua kemungkinan secara buta tidak praktis, sehingga diperlukan strategi memilih langkah yang cerdas dan membuang cabang yang pasti gagal sedini mungkin. Closed Tour bahkan lebih sulit lagi karena rute yang sudah menghabiskan 64 kotak masih bisa gagal pada syarat penutupnya. Meski begitu, Closed Tour punya sifat yang menguntungkan, yaitu karena hasilnya berupa siklus, rute yang sama dapat dimulai dari kotak mana pun pada siklus tersebut, dan sifat ini dimanfaatkan dalam implementasi.

---

## 2. Algoritma yang Digunakan

Program menyediakan dua algoritma yang dapat dipilih pengguna sehingga keduanya bisa dibandingkan langsung.

### 2.1 Backtracking Murni

Backtracking adalah pencarian depth-first search dengan prinsip coba, periksa, dan mundur bila gagal. Pencarian dimulai dari kotak awal yang ditandai sebagai kotak ke-0. Dari posisi sekarang dicari semua langkah kuda yang valid, yaitu yang masih di dalam papan dan belum dikunjungi. Salah satu langkah dipilih, kotak tujuannya ditandai sebagai dikunjungi, lalu proses yang sama diulang dari kotak tersebut secara rekursif. Bila seluruh 64 kotak sudah dikunjungi, perjalanan selesai, dan pada Closed Tour kotak terakhir juga harus dapat menyerang kotak awal. Bila suatu posisi tidak punya langkah valid padahal kotak belum habis, berarti pencarian menemui jalan buntu. Langkah terakhir dibatalkan, tanda kunjungannya dihapus, lalu langkah alternatif dari posisi sebelumnya dicoba.

Backtracking menjamin solusi akan ditemukan bila ada dan waktunya cukup. Namun pada papan 8 x 8, urutan percobaan yang buta sering membuat pencarian sangat lama karena banyak jalan buntu yang baru ketahuan di langkah-langkah akhir.

### 2.2 Backtracking + Heuristik Warnsdorff's Rule

Warnsdorff's Rule adalah aturan heuristik untuk menentukan urutan langkah. Dari posisi sekarang, kuda memilih dulu kotak tujuan yang memiliki jumlah langkah lanjutan paling sedikit, yang disebut derajat terkecil. Alasannya, kotak yang jalan keluarnya sedikit paling berisiko menjadi jalan buntu atau terisolasi kalau ditunda. Dengan mengunjunginya lebih awal, kuda membereskan kotak yang sulit lebih dulu dan menyisakan kotak yang mudah dijangkau untuk belakangan. Pada praktiknya, aturan ini membuat Open Tour pada papan 8 x 8 hampir selalu ditemukan tanpa backtracking sama sekali.

Aturan ini hanya mengubah urutan percobaan, sehingga tetap dipasang di dalam kerangka backtracking. Bila pilihan pertama ternyata gagal, program masih bisa mundur dan mencoba pilihan berikutnya, jadi kelengkapan pencarian tidak hilang.

### 2.3 Pruning untuk Closed Tour

Pada Closed Tour, Warnsdorff saja kadang belum cukup karena syarat penutup baru diperiksa di akhir. Karena itu ditambahkan pruning, yaitu pemangkasan cabang yang pasti gagal. Dasar pemikirannya, sebuah siklus Hamilton mengharuskan setiap simpul punya tepat dua sisi pada siklus. Maka setiap kotak yang belum dikunjungi harus masih punya minimal 2 tetangga yang bisa dipakai, yaitu tetangga yang berupa kotak belum dikunjungi, posisi kuda saat ini, atau kotak awal. Posisi kuda saat ini dan kotak awal disebut karena keduanya adalah dua ujung dari lintasan yang masih harus diselesaikan. Bila ada kotak belum dikunjungi dengan kurang dari 2 tetangga yang bisa dipakai, siklus mustahil diselesaikan, sehingga cabang tersebut langsung dibuang tanpa ditelusuri lebih dalam.

### 2.4 Memanfaatkan Sifat Siklus

Closed Tour adalah siklus, sehingga satu siklus yang sama dapat dibaca mulai dari kotak mana pun. Cukup dicari satu siklus dari kotak yang pencariannya stabil, yaitu kotak di pojok kiri bawah, lalu urutan kunjungannya diputar supaya dimulai dari kotak pilihan pengguna. Rute hasil rotasi tetap valid karena kotak terakhir pada urutan baru adalah tetangga satu langkah kuda dari kotak awal pada urutan baru.

### 2.5 Batas Pencarian

Mode Backtracking Murni tidak punya panduan memilih langkah sehingga bisa berjalan sangat lama. Karena itu program memberi batas 3.000.000 kali backtracking. Bila batas terlampaui, pencarian dihentikan dan program melaporkannya, sehingga program tidak menggantung.

---

## 3. Implementasi Algoritma dan Kode

Seluruh kode ada di satu berkas bernama knight_final.py. Penjelasan berikut mengikuti urutan bagian-bagian di dalamnya.

### 3.1 Konstanta dan Struktur Data

N bernilai 8 sebagai ukuran papan. MOVES adalah daftar 8 pasangan dx dan dy yang mewakili seluruh gerakan kuda, yaitu 2,1 lalu 1,2 lalu -1,2 lalu -2,1 lalu -2,-1 lalu -1,-2 lalu 1,-2 lalu 2,-1. Posisi baru dihitung dengan menambahkan dx ke x dan dy ke y. MAX_BACKTRACKS bernilai 3.000.000 sebagai batas jumlah backtracking.

SearchLimitReached adalah kelas exception yang dilempar saat jumlah backtracking melebihi batas. Exception dipilih karena pencarian bersifat rekursif dan dalam, sehingga cara paling mudah menghentikannya sekaligus dari kedalaman berapa pun adalah dengan melempar exception yang ditangkap di luar rekursi.

Papan direpresentasikan sebagai matriks 8 x 8 bernama board yang diakses dengan board[y][x]. Nilai -1 berarti kotak belum dikunjungi, sedangkan nilai 0 sampai 63 berarti kotak itu dikunjungi pada langkah ke sekian. Rute disimpan sebagai daftar path berisi pasangan x dan y sesuai urutan kunjungan. Jadi board dipakai untuk mengecek dengan cepat apakah sebuah kotak sudah dikunjungi, sedangkan path menyimpan urutan akhir yang akan digambar.

Untuk koordinat, x adalah kolom dari 0 sampai 7 mulai dari kiri, dan y adalah baris dari 0 sampai 7 mulai dari bawah, sesuai orientasi gambar matplotlib.

### 3.2 Fungsi Pendukung

Fungsi is_valid menerima x, y, dan board. Fungsi ini mengembalikan True bila kotak berada di dalam papan dan masih bernilai -1. Fungsi ini dipakai setiap kali program mengecek apakah sebuah langkah boleh diambil. 

Fungsi get_degree menghitung derajat sebuah kotak, yaitu berapa banyak dari 8 gerakan kuda yang menuju kotak valid. Caranya dengan memanggil is_valid untuk tiap gerakan lalu menghitung yang hasilnya True. Nilai ini menjadi dasar Warnsdorff's Rule.

Fungsi is_attacking mengecek apakah kotak pertama dapat menyerang kotak kedua, yaitu apakah ada satu gerakan di MOVES yang membawa kotak pertama tepat ke kotak kedua. Fungsi ini dipakai pada Closed Tour untuk memastikan kotak terakhir bertetangga dengan kotak awal.

### 3.3 Fungsi Pruning closed_tour_feasible

Fungsi ini mewujudkan pemangkasan yang dijelaskan pada pembahasan algoritma.

```python
def closed_tour_feasible(cx, cy, start_pos, board):
    sx, sy = start_pos
    for y in range(N):
        for x in range(N):
            if board[y][x] != -1:
                continue
            avail = 0
            for dx, dy in MOVES:
                px, py = x + dx, y + dy
                if not (0 <= px < N and 0 <= py < N):
                    continue
                if board[py][px] == -1 or (px, py) == (cx, cy) or (px, py) == (sx, sy):
                    avail += 1
                    if avail >= 2:
                        break
            if avail < 2:
                return False
    return True
```

Parameter cx dan cy adalah posisi kuda saat ini, dan start_pos adalah kotak awal. Keduanya adalah dua ujung lintasan yang masih harus diselesaikan. Fungsi memeriksa setiap kotak di papan dan melewati kotak yang sudah dikunjungi. Untuk setiap kotak yang belum dikunjungi, fungsi menghitung berapa tetangganya lewat 8 gerakan kuda yang masih bisa dipakai, yaitu kotak belum dikunjungi, posisi kuda saat ini, atau kotak awal. Penghitungan dihentikan lebih awal begitu mencapai 2 karena angka itu sudah cukup. Bila ada satu saja kotak yang jumlahnya kurang dari 2, fungsi mengembalikan False yang berarti cabang ini tidak mungkin menjadi siklus. Bila semua kotak lolos, fungsi mengembalikan True.

Pengecekan ini hanya syarat perlu. Lolos belum menjamin siklus ada, tetapi gagal pasti berarti tidak ada, sehingga pemangkasan ini aman dan tidak membuang solusi yang benar.

### 3.4 Fungsi Inti solve_tour

Fungsi ini adalah implementasi backtracking rekursif.

```python
def solve_tour(x, y, step, board, path, start_pos, closed_tour, use_warnsdorff, stats):
    if step == N * N:
        if closed_tour:
            return is_attacking(x, y, start_pos[0], start_pos[1])
        return True

    next_moves = []
    for dx, dy in MOVES:
        nx, ny = x + dx, y + dy
        if is_valid(nx, ny, board):
            degree = get_degree(nx, ny, board) if use_warnsdorff else 0
            next_moves.append((degree, nx, ny))

    if use_warnsdorff:
        next_moves.sort(key=lambda item: item[0])

    for _, nx, ny in next_moves:
        board[ny][nx] = step
        path.append((nx, ny))

        if closed_tour and use_warnsdorff and not closed_tour_feasible(nx, ny, start_pos, board):
            ok = False
        else:
            ok = solve_tour(nx, ny, step + 1, board, path, start_pos,
                            closed_tour, use_warnsdorff, stats)
        if ok:
            return True

        board[ny][nx] = -1
        path.pop()
        stats["backtracks"] += 1
        if stats["backtracks"] > MAX_BACKTRACKS:
            raise SearchLimitReached

    return False
```

Parameter x dan y adalah posisi kuda sekarang, dan step adalah nomor yang akan diberikan ke kotak berikutnya. Parameter board dan path adalah papan dan rute yang sedang dibangun, start_pos adalah kotak awal yang dipakai pada Closed Tour, closed_tour dan use_warnsdorff adalah pilihan mode dan algoritma, dan stats adalah dictionary penghitung backtracking. Alurnya dimulai dari kasus dasar. Nilai step menyatakan banyaknya kotak yang sudah dikunjungi, dan karena kotak awal bernilai 0, ketika step mencapai 64 berarti seluruh kotak sudah terisi. Pada Open Tour fungsi langsung mengembalikan True. Pada Closed Tour fungsi mengembalikan hasil is_attacking, yang bernilai True hanya bila kotak terakhir bisa menyerang kotak awal. Bila False, cabang ini dianggap gagal dan pencarian mundur.

Bila belum sampai kasus dasar, fungsi mengumpulkan kandidat. Untuk setiap dari 8 gerakan dihitung kotak tujuannya, dan bila valid, kotak itu dimasukkan ke next_moves bersama nilai derajatnya. Bila Warnsdorff tidak dipakai, derajat diisi 0 sehingga urutan kandidat mengikuti urutan MOVES, yang berarti pencarian buta. Bila Warnsdorff dipakai, kandidat diurutkan dari derajat terkecil ke terbesar, dan kandidat berderajat sama tetap mengikuti urutan MOVES karena pengurutan di Python bersifat stabil. Setiap kandidat lalu dicoba satu per satu. Kotak tujuan ditandai dengan nomor step pada board dan ditambahkan ke path. Khusus Closed Tour dengan Warnsdorff, closed_tour_feasible dipanggil lebih dulu, dan bila hasilnya gagal, rekursi tidak dilanjutkan sehingga cabang dipangkas. Bila lolos, fungsi memanggil dirinya sendiri dengan step ditambah satu dari posisi baru. Bila pemanggilan itu mengembalikan True, solusi sudah ditemukan dan True diteruskan ke atas tanpa membatalkan apa pun, sehingga isi path adalah rute final.

Bila gagal, dilakukan backtrack. Kotak dikembalikan ke -1, dihapus dari path, dan penghitung backtracking bertambah satu. Bila penghitung melebihi MAX_BACKTRACKS, SearchLimitReached dilempar untuk menghentikan seluruh pencarian. Bila tidak, loop lanjut ke kandidat berikutnya. Bila semua kandidat sudah dicoba dan tidak ada yang berhasil, fungsi mengembalikan False dan pemanggil sebelumnya akan mundur. Pruning sengaja hanya aktif bersama Warnsdorff. Dengan begitu mode Backtracking Murni benar-benar murni tanpa bantuan heuristik apa pun, dan dapat dipakai sebagai pembanding yang adil.

### 3.5 Fungsi run

Fungsi run menyiapkan papan dan menjalankan pencarian. Variabel rotate bernilai True hanya pada kombinasi Closed Tour dengan Warnsdorff. Bila True, pencarian dimulai dari kotak pojok kiri bawah, bukan dari kotak pilihan pengguna. Bila tidak, pencarian dimulai dari kotak pilihan pengguna. Papan dibuat berisi -1 semua, kotak awal diberi nilai 0, dan path diisi kotak awal. Fungsi solve_tour kemudian dipanggil di dalam blok try. Bila SearchLimitReached muncul, run mencatat bahwa batas terlampaui lewat limit_hit yang bernilai True. Bila solusi ditemukan dan rotate bernilai True, urutan path diputar. Posisi kotak pilihan pengguna dicari di path dengan path.index, lalu urutan disusun ulang menjadi dimulai dari kotak itu, yaitu bagian path dari indeks tersebut sampai akhir, diikuti bagian path dari awal sampai sebelum indeks tersebut. Hasilnya tetap siklus yang valid. Fungsi lalu mengembalikan status ditemukan atau tidak, status batas terlampaui, path, dan stats.

Jumlah backtracking pada Closed Tour dengan Warnsdorff berasal dari pencarian siklus di pojok kiri bawah, bukan dari kotak pilihan pengguna, karena pencarian memang dilakukan dari sana lalu diputar.

### 3.6 Fungsi draw_tour

Fungsi ini menggambar hasil dengan matplotlib. Pertama dibuat figur persegi berukuran 8 x 8 inci, lalu digambar garis grid papan catur dengan memplot 9 garis horizontal dan 9 garis vertikal berwarna abu-abu. Koordinat kotak diubah menjadi titik tengah kotak dengan menambah 0,5 pada x dan y. Garis lintasan hitam digambar menghubungkan titik-titik tengah sesuai urutan kunjungan, dan sebuah panah ditambahkan pada segmen terakhir untuk menunjukkan arah rute berakhir. Pada Closed Tour ditambahkan garis putus-putus merah dari kotak terakhir ke kotak awal untuk memperlihatkan attacking square.

Nomor langkah 1 sampai 64 ditulis pada setiap kotak di dalam lingkaran. Langkah pertama berlatar hijau, langkah terakhir berlatar merah muda, dan sisanya putih. Terakhir sumbu disembunyikan, aspek diatur persegi, dan judul yang memuat mode, algoritma, serta total backtracking dipasang sebelum gambar ditampilkan langsung lewat plt.show.

### 3.7 Fungsi Input dan Program Utama

Fungsi ask_choice menampilkan prompt dan terus mengulang sampai pengguna mengetik pilihan yang valid. Fungsi get_user_input meminta koordinat X dan Y awal dengan validasi, dan bila inputnya bukan bilangan bulat atau di luar 0 sampai 7, pengguna diminta mengulang. Setelah itu pengguna memilih mode dan algoritma.

Fungsi main memanggil get_user_input, menjalankan run sambil mengukur waktu dengan time.time, lalu mencetak ringkasan berisi posisi awal, mode, algoritma, total backtracking, dan waktu. Setelah itu ada tiga kemungkinan status. Bila solusi ditemukan, rute digambar dengan draw_tour. Bila pencarian dihentikan karena melebihi batas, pesan batas ditampilkan dan tidak ada gambar. Bila solusi tidak ditemukan dari titik awal tersebut, pesan itu yang ditampilkan.

### 3.8 Ringkasan Strategi Penyelesaian

| Mode | Algoritma | Strategi |
|------|-----------|----------|
| Open Tour | Backtracking Murni | DFS dengan urutan gerakan tetap sesuai MOVES |
| Open Tour | Backtracking + Warnsdorff | DFS dengan kandidat diurutkan dari derajat terkecil |
| Closed Tour | Backtracking Murni | DFS dengan urutan MOVES, syarat attacking square dicek di akhir |
| Closed Tour | Backtracking + Warnsdorff | Warnsdorff, pruning kelayakan siklus, pencarian dari pojok kiri bawah lalu rotasi |

---

## 4. Tabel Pengujian

Kolom hasil diisi dengan tangkapan layar dari keluaran terminal dan gambar rute.

| No | Contoh Tes | Hasil |
|----|------------|-------|
| 1 | Open Tour, Backtracking + Warnsdorff, kotak awal x=0 y=0 | ![](assets/testcase_1.png) |
| 2 | Open Tour, Backtracking + Warnsdorff, kotak awal x=3 y=4 | ![](assets/testcase_2.png) |
| 3 | Open Tour, Backtracking + Warnsdorff, kotak awal x=7 y=7 | ![](assets/testcase_3.png) |
| 4 | Closed Tour, Backtracking + Warnsdorff, kotak awal x=0 y=0 | ![](assets/testcase_4.png) |
| 5 | Closed Tour, Backtracking + Warnsdorff, kotak awal x=3 y=4 | ![](assets/testcase_5.png) |
| 6 | Closed Tour, Backtracking + Warnsdorff, kotak awal x=7 y=7 | ![](assets/testcase_6.png) |
| 7 | Closed Tour, Backtracking + Warnsdorff, kotak awal x=2 y=5 | ![](assets/tc_7.png) |
| 8 | Open Tour, Backtracking Murni, kotak awal x=0 y=0 | ![](assets/tc_8.png) |
| 9 | Closed Tour, Backtracking Murni, kotak awal x=0 y=0 | ![](assets/tc_9.png) |
| 10 | Input koordinat di luar rentang, misalnya X diisi 8 | ![](assets/tc_10.png) |
| 11 | Input koordinat bukan angka, misalnya X diisi a | ![](assets/tc_11.png) |
| 12 | Pilihan mode atau algoritma tidak valid, misalnya mengetik 3 | ![](assets/tc_12.png) |

---

## 5. Cara Menjalankan Program

### 5.1 Prasyarat

Program membutuhkan Python 3.8 atau lebih baru, library matplotlib, dan lingkungan desktop yang bisa menampilkan jendela grafis karena hasil ditampilkan lewat jendela matplotlib. Pada sebagian instalasi Linux perlu juga paket tkinter.

Versi Python bisa dicek dengan menjalankan perintah berikut di terminal.

```python --version```

Pada Linux dan macOS, bila perintah itu tidak ditemukan atau menunjukkan Python 2, gunakan python3.

### 5.2 Langkah Umum

Unduh atau clone repositori ini, lalu masuk ke folder yang berisi knight_final.py. Pasang matplotlib, jalankan programnya, lalu isi input sesuai petunjuk di layar. Perintah lengkapnya berbeda tiap sistem operasi seperti di bawah ini.

### 5.3 Windows

Buka Command Prompt atau PowerShell di folder program, lalu jalankan dua perintah berikut.

```
pip install matplotlib
python knight_final.py
```

Bila perintah python tidak dikenali, coba py knight_final.py.

### 5.4 Linux

Buka terminal di folder program, lalu jalankan dua perintah berikut.
```
pip3 install matplotlib
python3 knight_final.py
```
Bila jendela gambar tidak muncul, pasang tkinter. Pada Ubuntu atau Debian perintahnya sebagai berikut.

```sudo apt install python3-tk```

Bila pip menolak memasang paket secara global, gunakan virtual environment dengan perintah berikut.
```
python3 -m venv venv
source venv/bin/activate
pip install matplotlib
python knight_final.py
```
### 5.5 macOS

Buka Terminal di folder program, lalu jalankan dua perintah berikut.
```
pip3 install matplotlib
python3 knight_final.py
```
### 5.6 Panduan Penggunaan

Setelah program berjalan, masukkan koordinat X awal dari 0 sampai 7, dihitung dari kiri, lalu koordinat Y awal dari 0 sampai 7, dihitung dari bawah. Selanjutnya pilih mode tour dengan mengetik 1 untuk Open Tour atau 2 untuk Closed Tour, kemudian pilih algoritma dengan mengetik 1 untuk Backtracking Murni atau 2 untuk Backtracking + Heuristik Warnsdorff's Rule.

Program mencetak ringkasan hasil di terminal berisi posisi awal, mode, algoritma, total backtracking, waktu, dan status. Bila solusi ditemukan, jendela gambar muncul berisi papan 8 x 8 dengan rute dan nomor langkah. Langkah 1 berwarna hijau dan langkah 64 berwarna merah muda. Pada Closed Tour ada garis putus-putus merah dari langkah 64 kembali ke langkah 1. Tutup jendela untuk mengakhiri program.

Contoh sesi untuk Open Tour dengan Warnsdorff dari kotak x=0 y=0 adalah sebagai berikut.

=== KONFIGURASI KNIGHT'S TOUR 8x8 ===
Koordinat X awal 0-7: 0
Koordinat Y awal 0-7: 0

Pilih Mode Tour:
1. Open Tour
2. Closed Tour
Pilihan mode: 1

Pilih Algoritma:
1. Backtracking Murni
2. Backtracking + Heuristik Warnsdorff's Rule
Pilihan algoritma: 2

Untuk hasil yang cepat, gunakan Backtracking + Warnsdorff. Backtracking Murni disediakan sebagai pembanding dan pada papan 8 x 8 sering berhenti karena melebihi batas 3.000.000 backtracking. Batas ini dapat diubah lewat konstanta MAX_BACKTRACKS di bagian atas berkas.
