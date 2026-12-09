try:
    from backend.m4_graf_tree import buat_peta_surabaya
except ImportError:
    from m4_graf_tree import buat_peta_surabaya


# =====================================================================
# 1. ALGORITMA DIJKSTRA (MENCARI JALUR TERPENDEK ANTAR DUA TITIK)
# =====================================================================
def dijkstra(graf, id_awal, id_tujuan):
    # Siapkan catatan jarak awal (semua tak hingga, kecuali titik awal = 0)
    jarak = {}
    parent = {}
    for id_node in graf.nodes:
        jarak[id_node] = float("inf")
        parent[id_node] = None
    jarak[id_awal] = 0.0

    # Daftar simpul yang belum selesai diperiksa
    belum_dikunjungi = list(graf.nodes.keys())

    while len(belum_dikunjungi) > 0:
        # Langkah A: Cari simpul dengan jarak paling kecil secara manual
        sekarang = None
        jarak_terkecil = float("inf")
        for node in belum_dikunjungi:
            if jarak[node] < jarak_terkecil:
                jarak_terkecil = jarak[node]
                sekarang = node

        # Berhenti jika tidak ada jalan terhubung atau sudah sampai tujuan
        if sekarang is None or sekarang == id_tujuan:
            break

        belum_dikunjungi.remove(sekarang)

        # Langkah B: Periksa semua jalan tetangga dari posisi 'sekarang'
        for tetangga, jarak_jalan in graf.adj_list[sekarang]:
            if tetangga in belum_dikunjungi:
                jarak_baru = jarak[sekarang] + jarak_jalan
                # Jika lewat 'sekarang' lebih dekat, perbarui catatan jarak & parent
                if jarak_baru < jarak[tetangga]:
                    jarak[tetangga] = round(jarak_baru, 2)
                    parent[tetangga] = sekarang

    # Susun ulang jalur dari tujuan mundur ke awal menggunakan 'parent' (Tree)
    jalur = []
    titik = id_tujuan
    while titik is not None:
        jalur.append(titik)
        titik = parent[titik]
    jalur.reverse()

    return round(jarak[id_tujuan], 2), jalur


# =====================================================================
# 2. MODE 1: RUTE SESUAI URUTAN INPUT PENGGUNA
# =====================================================================
def hitung_rute_sesuai_urutan(graf, id_awal, daftar_tujuan):
    titik_kunjungan = [id_awal] + list(daftar_tujuan)
    rincian_ruas = []
    jalur_lengkap = []
    total_jarak = 0.0

    # Hitung jarak Dijkstra dari satu titik ke titik berikutnya secara berurutan
    for i in range(len(titik_kunjungan) - 1):
        asal = titik_kunjungan[i]
        tujuan = titik_kunjungan[i + 1]

        jarak_ruas, jalur_ruas = dijkstra(graf, asal, tujuan)
        total_jarak = round(total_jarak + jarak_ruas, 2)

        rincian_ruas.append({
            "dari": asal,
            "ke": tujuan,
            "jarak_km": jarak_ruas,
            "jalur": jalur_ruas
        })

        # Gabungkan koordinat jalur tanpa menduplikasi titik sambungan
        if len(jalur_lengkap) == 0:
            jalur_lengkap.extend(jalur_ruas)
        else:
            jalur_lengkap.extend(jalur_ruas[1:])

    return {
        "mode": "Sesuai Urutan",
        "urutan_tujuan": titik_kunjungan,
        "rincian_ruas": rincian_ruas,
        "jalur_peta": jalur_lengkap,
        "total_jarak_km": total_jarak
    }


# =====================================================================
# 3. MODE 2: RUTE OTOMATIS (GREEDY ALGORITHM / NEAREST NEIGHBOR)
# =====================================================================
def hitung_rute_greedy(graf, id_awal, daftar_tujuan):
    posisi_sekarang = id_awal
    sisa_tujuan = list(daftar_tujuan)

    urutan_tujuan = [id_awal]
    rincian_ruas = []
    jalur_lengkap = []
    total_jarak = 0.0

    # Ulangi selama masih ada titik tujuan yang belum dikunjungi
    while len(sisa_tujuan) > 0:
        tujuan_terdekat = None
        jarak_terdekat = float("inf")
        jalur_terdekat = []

        # Cek jarak ke SEMUA sisa tujuan, lalu pilih yang paling dekat (Greedy)
        for kandidat in sisa_tujuan:
            jarak_kandidat, jalur_kandidat = dijkstra(graf, posisi_sekarang, kandidat)
            if jarak_kandidat < jarak_terdekat:
                jarak_terdekat = jarak_kandidat
                tujuan_terdekat = kandidat
                jalur_terdekat = jalur_kandidat

        # Pindah ke tujuan terdekat yang terpilih
        total_jarak = round(total_jarak + jarak_terdekat, 2)
        urutan_tujuan.append(tujuan_terdekat)
        rincian_ruas.append({
            "dari": posisi_sekarang,
            "ke": tujuan_terdekat,
            "jarak_km": jarak_terdekat,
            "jalur": jalur_terdekat
        })

        if len(jalur_lengkap) == 0:
            jalur_lengkap.extend(jalur_terdekat)
        else:
            jalur_lengkap.extend(jalur_terdekat[1:])

        # Hapus tujuan yang sudah dikunjungi dan perbarui posisi kurir
        sisa_tujuan.remove(tujuan_terdekat)
        posisi_sekarang = tujuan_terdekat

    return {
        "mode": "Otomatis (Greedy)",
        "urutan_tujuan": urutan_tujuan,
        "rincian_ruas": rincian_ruas,
        "jalur_peta": jalur_lengkap,
        "total_jarak_km": total_jarak
    }


# =====================================================================
# PENGUJIAN MANDIRI M6
# =====================================================================
if __name__ == "__main__":
    peta_sby = buat_peta_surabaya()

    # Contoh kasus: Mulai dari ITS, pengguna memasukkan tujuan acak: TP, MULYOSARI, KBS
    awal = "ITS"
    tujuan_user = ["TP", "MULYOSARI", "KBS"]

    hasil_manual = hitung_rute_sesuai_urutan(peta_sby, awal, tujuan_user)
    hasil_greedy = hitung_rute_greedy(peta_sby, awal, tujuan_user)

    print("=== 1. MODE SESUAI URUTAN ===")
    print("Urutan Kunjungan :", " -> ".join(hasil_manual["urutan_tujuan"]))
    for ruas in hasil_manual["rincian_ruas"]:
        print(f"  * {ruas['dari']} ke {ruas['ke']} : {ruas['jarak_km']} km (lewat: {' -> '.join(ruas['jalur'])})")
    print(f"Total Jarak      : {hasil_manual['total_jarak_km']} km\n")

    print("=== 2. MODE OTOMATIS (GREEDY) ===")
    print("Urutan Kunjungan :", " -> ".join(hasil_greedy["urutan_tujuan"]))
    for ruas in hasil_greedy["rincian_ruas"]:
        print(f"  * {ruas['dari']} ke {ruas['ke']} : {ruas['jarak_km']} km (lewat: {' -> '.join(ruas['jalur'])})")
    print(f"Total Jarak      : {hasil_greedy['total_jarak_km']} km")