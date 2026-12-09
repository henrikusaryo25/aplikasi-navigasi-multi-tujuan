import math

# =====================================================================
# 1. CLASS SIMPUL LOKASI (NODE / VERTEX PADA GRAPH)
# Menyimpan identitas lokasi beserta koordinat asli GPS (Latitude, Longitude)
# =====================================================================
class LokasiNode:
    def __init__(self, id_lokasi, nama, lat, lng):
        self.id = id_lokasi      # Kode singkat, misal: "ITS", "GUBENG"
        self.nama = nama         # Nama lengkap tempat
        self.lat = lat           # Garis Lintang (Latitude) untuk OpenStreetMap
        self.lng = lng           # Garis Bujur (Longitude) untuk OpenStreetMap


# =====================================================================
# 2. CLASS TREE PELACAK RUTE (SHORTEST-PATH TREE)
# Menyimpan jejak 'parent' agar rute dari tujuan bisa dilacak balik ke awal
# =====================================================================
class TreeNode:
    def __init__(self, id_lokasi, parent=None, jarak_kumulatif=0.0):
        self.id_lokasi = id_lokasi
        self.parent = parent                  # Pointer ke simpul sebelumnya
        self.jarak_kumulatif = jarak_kumulatif

    def dapatkan_jalur(self):
        """Menelusuri pointer parent dari tujuan mundur hingga ke titik awal."""
        jalur = []
        sekarang = self
        while sekarang is not None:
            jalur.append(sekarang.id_lokasi)
            sekarang = sekarang.parent
        jalur.reverse()  # Dibalik agar urut dari Titik Awal -> Titik Tujuan
        return jalur


# =====================================================================
# 3. CLASS GRAPH PETA JALAN (WEIGHTED UNDIRECTED GRAPH)
# Menggunakan Adjacency List untuk menyimpan jaringan jalan & bobot jaraknya
# =====================================================================
class PetaGraph:
    def __init__(self):
        self.nodes = {}          # Menyimpan objek LokasiNode {id: LokasiNode}
        self.adj_list = {}       # Menyimpan tetangga & jarak {id: [(id_tetangga, jarak_km), ...]}

    def tambah_lokasi(self, id_lokasi, nama, lat, lng):
        if id_lokasi not in self.nodes:
            self.nodes[id_lokasi] = LokasiNode(id_lokasi, nama, lat, lng)
            self.adj_list[id_lokasi] = []

    def hitung_jarak_haversine(self, node1, node2):
        """Menghitung jarak nyata (km) antara dua titik GPS di permukaan bumi."""
        R = 6371.0  # Radius bumi dalam kilometer
        lat1, lon1 = math.radians(node1.lat), math.radians(node1.lng)
        lat2, lon2 = math.radians(node2.lat), math.radians(node2.lng)

        dlat = lat2 - lat1
        dlon = lon2 - lon1

        a = math.sin(dlat / 2)**2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2)**2
        c = 2 * math.atan2(math.sqrt(a), math.sqrt(1 - a))
        return round(R * c, 2)

    def tambah_jalan(self, id_asal, id_tujuan, faktor_liku=1.25):
        """
        Menghubungkan dua lokasi sebagai jalan dua arah (Undirected Edge).
        faktor_liku=1.25 menyesuaikan jarak lurus udara dengan belokan jalan raya.
        """
        if id_asal in self.nodes and id_tujuan in self.nodes:
            jarak_lurus = self.hitung_jarak_haversine(self.nodes[id_asal], self.nodes[id_tujuan])
            jarak_jalan = round(jarak_lurus * faktor_liku, 2)

            self.adj_list[id_asal].append((id_tujuan, jarak_jalan))
            self.adj_list[id_tujuan].append((id_asal, jarak_jalan))


# =====================================================================
# 4. DATASET JARINGAN JALAN SURABAYA (13 TITIK LOKASI NYATA)
# =====================================================================
def buat_peta_surabaya():
    peta = PetaGraph()

    # Daftar Titik Lokasi (ID, Nama Tempat, Latitude, Longitude)
    daftar_titik = [
        ("ITS", "Bundaran Kampus ITS Sukolilo", -7.2823, 112.7949),
        ("MULYOSARI", "Pakuwon City / Mulyosari", -7.2718, 112.8055),
        ("UNAIR_C", "Universitas Airlangga Kampus C", -7.2687, 112.7846),
        ("GALAXY", "Galaxy Mall Surabaya", -7.2756, 112.7819),
        ("KERTAJAYA", "Bundaran Kertajaya Indah", -7.2795, 112.7812),
        ("SOETOMO", "RSUD Dr. Soetomo", -7.2683, 112.7583),
        ("GUBENG", "Stasiun Surabaya Gubeng", -7.2654, 112.7521),
        ("TP", "Tunjungan Plaza", -7.2624, 112.7381),
        ("BRATANG", "Terminal Bratang", -7.2995, 112.7663),
        ("KBS", "Kebun Binatang Surabaya (KBS)", -7.2959, 112.7376),
        ("PASAR_TURI", "Stasiun Surabaya Pasar Turi", -7.2481, 112.7311),
        ("ROYAL_PLAZA", "Royal Plaza Surabaya", -7.3092, 112.7344),
        ("CIPUTRA", "Ciputra World Surabaya", -7.2926, 112.7197),
    ]

    for id_lok, nama, lat, lng in daftar_titik:
        peta.tambah_lokasi(id_lok, nama, lat, lng)

    # Ruas Jalan Penghubung antar Lokasi (Edges)
    daftar_jalan = [
        ("ITS", "MULYOSARI"),
        ("ITS", "KERTAJAYA"),
        ("MULYOSARI", "UNAIR_C"),
        ("UNAIR_C", "GALAXY"),
        ("GALAXY", "KERTAJAYA"),
        ("UNAIR_C", "SOETOMO"),
        ("KERTAJAYA", "BRATANG"),
        ("SOETOMO", "GUBENG"),
        ("SOETOMO", "KERTAJAYA"),
        ("GUBENG", "TP"),
        ("GUBENG", "BRATANG"),
        ("GUBENG", "KBS"),
        ("SOETOMO", "BRATANG"),
        ("BRATANG", "KBS"),
        ("TP", "KBS"),
        ("TP", "PASAR_TURI"),
        ("GUBENG", "PASAR_TURI"),
        ("KBS", "ROYAL_PLAZA"),
        ("BRATANG", "ROYAL_PLAZA"),
        ("ROYAL_PLAZA", "CIPUTRA"),
        ("TP", "CIPUTRA"),
        ("KBS", "CIPUTRA"),
    ]

    for asal, tujuan in daftar_jalan:
        peta.tambah_jalan(asal, tujuan)

    return peta


# =====================================================================
# PENGUJIAN MANDIRI M4
# =====================================================================
if __name__ == "__main__":
    peta_sby = buat_peta_surabaya()
    print(f"Berhasil membangun Graph dengan {len(peta_sby.nodes)} titik lokasi.")
    print("\nContoh Adjacency List dari Bundaran ITS:")
    for tetangga, jarak in peta_sby.adj_list["ITS"]:
        print(f"  -> {peta_sby.nodes[tetangga].nama} ({tetangga}) : {jarak} km")

    # Simulasi kecil TreeNode: ITS -> KERTAJAYA -> BRATANG
    root = TreeNode("ITS", parent=None, jarak_kumulatif=0)
    cabang1 = TreeNode("KERTAJAYA", parent=root, jarak_kumulatif=1.9)
    cabang2 = TreeNode("BRATANG", parent=cabang1, jarak_kumulatif=4.8)
    print("\nContoh Rekonstruksi Rute dari TreeNode:", cabang2.dapatkan_jalur())