# Tugas Praktikum Teori Graf

- **Kelompok:** 5
- **Kelas:** Teori Graf (A)
- **Anggota:**
  | No | Nama | NRP |
  |--- | --- | --- |
  | 1. | Anang Ardhiansyah | 5025251118 |
  | 2. | Made Joshua Ama Ede | 5025251150 |
  | 3. | Wanhardo Jawak | 5025251155 |

## Program

### 1. Longest Increasing Subsequence (LIS)

Program mencari satu subsekuens naik ketat terpanjang dari deret bilangan
bulat. Dalam pemodelan graf, setiap posisi pada deret merupakan simpul dan
terdapat sisi berarah dari posisi `i` ke `j` jika `i < j` dan nilainya
meningkat. Implementasinya menggunakan pencarian biner (_patience sorting_)
dan melacak pendahulu untuk menyusun kembali subsekuens.

- **Kompleksitas:** waktu `O(n log n)`, ruang `O(n)`.
- **Kode dan petunjuk lengkap:** [largest-monotonically-increase-subsuqence/](./largest-monotonically-increase-subsuqence/README.md)
- **Menjalankan** (PowerShell dari folder utama):

  ```powershell
  python .\largest-monotonically-increase-subsuqence\main.py 10 9 2 5 3 7 101 18
  ```

- **Menjalankan tes** dari folder program:

  ```powershell
  cd .\largest-monotonically-increase-subsuqence
  python -m unittest -v
  ```

### 2. Knight's Tour

Program mencari rute kuda pada papan catur `8 x 8` sehingga setiap kotak
dikunjungi tepat satu kali. Pengguna dapat memilih **Open Tour** atau
**Closed Tour**, serta **Backtracking Murni** atau backtracking dengan
heuristik Warnsdorff. Rute yang ditemukan ditampilkan sebagai visualisasi
papan catur.

- **Kode:** [the-knights-tour/src/knight_final.py](./the-knights-tour/src/knight_final.py)
- **Petunjuk dan pembahasan lengkap:** [the-knights-tour/README.md](./the-knights-tour/README.md)
- **Persyaratan:** Python 3.9 atau lebih baru, `matplotlib`, dan lingkungan
  desktop yang mendukung jendela grafik.
- **Menjalankan** (PowerShell dari folder utama):

  ```powershell
  python -m pip install matplotlib
  python .\the-knights-tour\src\knight_final.py
  ```

  Ikuti petunjuk di terminal untuk memasukkan koordinat awal, mode tour, dan
  algoritma.
