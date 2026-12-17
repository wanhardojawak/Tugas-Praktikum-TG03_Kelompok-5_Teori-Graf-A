import sys
import time
import matplotlib.pyplot as plt
sys.setrecursionlimit(10000)

N = 8 # uk ppan catur
MOVES = [
    (2, 1), (1, 2), (-1, 2), (-2, 1),
    (-2, -1), (-1, -2), (1, -2), (2, -1)
]

MAX_BACKTRACKS = 3_000_000


class SearchLimitReached(Exception):
    """jumlah backtracking melebihi batas."""
    pass


def is_valid(x, y, board):
    """memastikan titik masih di dalam papan."""
    return 0 <= x < N and 0 <= y < N and board[y][x] == -1


def get_degree(x, y, board):
    """Warnsdorff's Rule: jumlah langkah valid berikutnya dari posisi (x, y)."""
    count = 0
    for dx, dy in MOVES:
        if is_valid(x + dx, y + dy, board):
            count += 1
    return count


def is_attacking(x1, y1, x2, y2):
    """cek apakah posisi akhir (x1, y1) bisa menyerang posisi awal (x2, y2)."""
    for dx, dy in MOVES:
        if x1 + dx == x2 and y1 + dy == y2:
            return True
    return False


def closed_tour_feasible(cx, cy, start_pos, board):
    """
    Pruning khusus Closed Tour.
    Setiap kotak yang belum dikunjungi harus punya minimal 2 tetangga yang
    masih bisa dipakai (kotak belum dikunjungi, posisi kuda sekarang, atau
    kotak awal). Kalau tidak, siklus tidak mungkin selesai sehingga cabang dibuang.
    """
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


def solve_tour(x, y, step, board, path, start_pos, closed_tour, use_warnsdorff, stats):
    """algoritma rekursif Backtracking (opsi: Warnsdorff's Rule + pruning Closed Tour)."""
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

    # Warnsdorff's Rule: urut dari jumlah jalan keluar paling sedikit
    if use_warnsdorff:
        next_moves.sort(key=lambda item: item[0])

    for _, nx, ny in next_moves:
        board[ny][nx] = step
        path.append((nx, ny))

        # Pruning Closed Tour (di mode heuristik saja)
        if closed_tour and use_warnsdorff and not closed_tour_feasible(nx, ny, start_pos, board):
            ok = False
        else:
            ok = solve_tour(nx, ny, step + 1, board, path, start_pos,
                            closed_tour, use_warnsdorff, stats)
        if ok:
            return True

        # Backtrack
        board[ny][nx] = -1
        path.pop()
        stats["backtracks"] += 1
        if stats["backtracks"] > MAX_BACKTRACKS:
            raise SearchLimitReached

    return False


def draw_tour(path, mode_label, algo_label, total_backtracks, closed_tour=False):
    """menggambar grid 8x8, garis rute perjalanan, dan nomor langkah di tiap kotak."""
    fig, ax = plt.subplots(figsize=(8, 8))

    # garis grid papan catur
    for i in range(N + 1):
        ax.plot([0, N], [i, i], color='gray', linewidth=0.8)
        ax.plot([i, i], [0, N], color='gray', linewidth=0.8)

    # titik tengah kotak
    xs = [p[0] + 0.5 for p in path]
    ys = [p[1] + 0.5 for p in path]

    # garis lintasan
    ax.plot(xs, ys, color='black', linewidth=1.2, zorder=2)

    # panah di akhir lintasan
    ax.annotate('', xy=(xs[-1], ys[-1]), xytext=(xs[-2], ys[-2]),
                arrowprops=dict(arrowstyle='->', color='black', lw=1.5), zorder=4)

    # garis merah untuk closed tour
    if closed_tour:
        ax.plot([xs[-1], xs[0]], [ys[-1], ys[0]], color='red',
                linestyle='--', linewidth=1.2, zorder=3)

    # nomor langkah
    for i, (x, y) in enumerate(zip(xs, ys), start=1):
        if i == 1:
            fc = 'lightgreen'   # langkah awal
        elif i == len(path):
            fc = 'salmon'       # langkah akhir
        else:
            fc = 'white'
        ax.text(x, y, str(i), ha='center', va='center',
                fontsize=9, fontweight='bold', color='black', zorder=5,
                bbox=dict(boxstyle='circle,pad=0.2', fc=fc, ec='gray', lw=0.6))

    ax.set_xlim(0, N)
    ax.set_ylim(0, N)
    ax.set_aspect('equal')
    ax.axis('off')
    plt.title(
        f"Knight's Tour - {mode_label}\n"
        f"Algoritma: {algo_label} | Total Backtracking: {total_backtracks:,}",
        fontsize=11, pad=12
    )
    plt.tight_layout()
    plt.show()


def ask_choice(prompt, valid=("1", "2")):
    while True:
        c = input(prompt).strip()
        if c in valid:
            return c
        print(f"Pilihan tidak valid. Ketik salah satu dari: {', '.join(valid)}.")


def get_user_input():
    """input user"""
    print("=== KONFIGURASI KNIGHT'S TOUR (8x8) ===")
    while True:
        try:
            start_x = int(input("Koordinat X awal (0-7): "))
            start_y = int(input("Koordinat Y awal (0-7): "))
            if 0 <= start_x < N and 0 <= start_y < N:
                break
            print("Koordinat harus berada di antara 0-7.\n")
        except ValueError:
            print("Input tidak valid. Masukkan bilangan bulat 0-7.\n")

    print("\nPilih Mode Tour:")
    print("1. Open Tour")
    print("2. Closed Tour")
    is_closed = ask_choice("Pilihan mode: ") == "2"

    print("\nPilih Algoritma:")
    print("1. Backtracking Murni")
    print("2. Backtracking + Heuristik Warnsdorff's Rule")
    use_warnsdorff = ask_choice("Pilihan algoritma: ") == "2"

    return start_x, start_y, is_closed, use_warnsdorff


def run(start_x, start_y, is_closed, use_warnsdorff):
    """
    searching.
    *khusus Closed Tour + Warnsdorff: cari satu siklus dari kotak (0,0) lalu putar urutannya
    agar dimulai dari kotak yang dipilih user.
    """
    rotate = is_closed and use_warnsdorff
    sx, sy = (0, 0) if rotate else (start_x, start_y)

    board = [[-1 for _ in range(N)] for _ in range(N)]
    board[sy][sx] = 0
    path = [(sx, sy)]
    stats = {"backtracks": 0}
    try:
        found = solve_tour(sx, sy, 1, board, path, (sx, sy),
                           is_closed, use_warnsdorff, stats)
        limit_hit = False
    except SearchLimitReached:
        found, limit_hit = False, True

    if found and rotate:
        i = path.index((start_x, start_y))
        path = path[i:] + path[:i]
    return found, limit_hit, path, stats


def main():
    start_x, start_y, is_closed, use_warnsdorff = get_user_input()

    mode_label = "Closed Tour" if is_closed else "Open Tour"
    algo_label = "Backtracking + Warnsdorff" if use_warnsdorff else "Backtracking Murni"

    t0 = time.time()
    found, limit_hit, path, stats = run(start_x, start_y, is_closed, use_warnsdorff)
    elapsed = time.time() - t0

    print("\n=== HASIL EKSEKUSI ===")
    print(f"Posisi Awal        : ({start_x}, {start_y})")
    print(f"Mode               : {mode_label}")
    print(f"Algoritma          : {algo_label}")
    print(f"Total Backtracking : {stats['backtracks']:,} kali")
    print(f"Waktu              : {elapsed:.2f} detik")

    if found:
        print("Status             : Solusi ditemukan")
        draw_tour(path, mode_label, algo_label, stats["backtracks"],
                  closed_tour=is_closed)
    elif limit_hit:
        print(f"Status             : Dihentikan, melebihi batas {MAX_BACKTRACKS:,} backtracking.")
    else:
        print("Status             : Solusi tidak ditemukan dari titik awal tersebut.")


if __name__ == "__main__":
    main()