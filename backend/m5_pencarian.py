from collections import deque

# Mendukung pemanggilan baik dijalankan langsung maupun di-import dari app.py
try:
    from backend.m4_graf_tree import buat_peta_surabaya, TreeNode
except ImportError:
    from m4_graf_tree import buat_peta_surabaya, TreeNode


# =====================================================================
# 1. ALGORITMA BFS (BREADTH-FIRST SEARCH)
# Menggunakan Queue (FIFO) untuk menelusuri graf lapis demi lapis
# =====================================================================
def bfs_telusur_dan_rute(graf, id_awal, id_tujuan=None):
    """
    Menjalankan BFS dari id_awal.
    - Mengembalikan urutan kunjungan node (traversal),
    - Daftar semua lokasi yang bisa dijangkau (reachable),
    - Serta jalur dengan jumlah persimpangan (hops) paling sedikit jika id_tujuan diisi.
    """
    if id_awal not in graf.nodes:
        return [], set(), []

    visited = set([id_awal])
    queue = deque([TreeNode(id_awal, parent=None, jarak_kumulatif=0)])
    urutan_kunjungan = []
    jalur_hops_terdikit = []

    while queue:
        # Ambil simpul paling depan dari antrean (FIFO)
        simpul_sekarang = queue.popleft()
        id_sekarang = simpul_sekarang.id_lokasi
        urutan_kunjungan.append(id_sekarang)

        # Jika tujuan ditemukan, rekam jalur dari TreeNode
        if id_tujuan and id_sekarang == id_tujuan and not jalur_hops_terdikit:
            jalur_hops_terdikit = simpul_sekarang.dapatkan_jalur()

        # Cek semua tetangga yang terhubung langsung
        for id_tetangga, jarak_ruas in graf.adj_list[id_sekarang]:
            if id_tetangga not in visited:
                visited.add(id_tetangga)
                node_baru = TreeNode(
                    id_tetangga,
                    parent=simpul_sekarang,
                    jarak_kumulatif=simpul_sekarang.jarak_kumulatif + jarak_ruas
                )
                queue.append(node_baru)

    return urutan_kunjungan, visited, jalur_hops_terdikit


# =====================================================================
# 2. ALGORITMA DFS (DEPTH-FIRST SEARCH)
# Menggunakan Stack (LIFO) untuk menelusuri cabang jalan sedalam mungkin
# =====================================================================
def dfs_telusur(graf, id_awal):
    """
    Menjalankan DFS iteratif menggunakan Stack untuk melihat pola penelusuran
    mendalam dan memastikan seluruh komponen graf terhubung.
    """
    if id_awal not in graf.nodes:
        return [], set()

    visited = set()
    stack = [id_awal]  # Tumpukan LIFO
    urutan_kunjungan = []

    while stack:
        # Ambil simpul paling atas dari tumpukan (LIFO)
        id_sekarang = stack.pop()

        if id_sekarang not in visited:
            visited.add(id_sekarang)
            urutan_kunjungan.append(id_sekarang)

            # Masukkan tetangga ke stack secara terbalik agar urutan cek tetap rapi dari kiri ke kanan
            for id_tetangga, _ in reversed(graf.adj_list[id_sekarang]):
                if id_tetangga not in visited:
                    stack.append(id_tetangga)

    return urutan_kunjungan, visited


# =====================================================================
# 3. FUNGSI VALIDASI MULTI-TUJUAN (DIPAKAI SEBELUM ROUTING)
# Memastikan titik awal dan semua tujuan saling terhubung di peta
# =====================================================================
def cek_konektivitas_tujuan(graf, id_awal, daftar_tujuan):
    _, lokasi_terjangkau, _ = bfs_telusur_dan_rute(graf, id_awal)
    tujuan_tidak_terjangkau = [t for t in daftar_tujuan if t not in lokasi_terjangkau]

    return {
        "semua_terjangkau": len(tujuan_tidak_terjangkau) == 0,
        "tujuan_gagal": tujuan_tidak_terjangkau,
        "total_terjangkau": len(lokasi_terjangkau)
    }


# =====================================================================
# PENGUJIAN MANDIRI M5
# =====================================================================
if __name__ == "__main__":
    peta_sby = buat_peta_surabaya()

    urutan_bfs, _, jalur_sedikit_transit = bfs_telusur_dan_rute(peta_sby, "ITS", "TP")
    urutan_dfs, _ = dfs_telusur(peta_sby, "ITS")

    print("=== PERBANDINGAN PENELUSURAN DARI BUNDARAN ITS ===")
    print("Urutan Kunjungan BFS (Melebar) :", " -> ".join(urutan_bfs))
    print("Urutan Kunjungan DFS (Mendalam):", " -> ".join(urutan_dfs))
    print("\nRute Persimpangan Terdikit (BFS) ITS ke Tunjungan Plaza:")
    print(" -> ".join(jalur_sedikit_transit))

    hasil_cek = cek_konektivitas_tujuan(peta_sby, "ITS", ["GUBENG", "KBS", "TP"])
    print("\nStatus Validasi Tujuan:", hasil_cek)