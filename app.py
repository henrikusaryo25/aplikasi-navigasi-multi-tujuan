from flask import Flask, render_template, request, jsonify

# Mengimpor fungsi dari modul M4, M5, dan M6 yang sudah dibuat
from backend.m4_graf_tree import buat_peta_surabaya
from backend.m5_pencarian import cek_konektivitas_tujuan, bfs_telusur_dan_rute, dfs_telusur
from backend.m6_peta import hitung_rute_sesuai_urutan, hitung_rute_greedy

app = Flask(__name__)

# Membangun Graph peta Surabaya saat aplikasi pertama kali dijalankan
peta_surabaya = buat_peta_surabaya()


# =====================================================================
# 1. HALAMAN UTAMA: MENGIRIM DATA TITIK & JALAN KE PETA BROWSER
# =====================================================================
@app.route("/")
def halaman_utama():
    # Siapkan daftar 10 titik lokasi untuk ditampilkan di peta
    daftar_lokasi = []
    for id_lok, node in peta_surabaya.nodes.items():
        daftar_lokasi.append({
            "id": node.id,
            "nama": node.nama,
            "lat": node.lat,
            "lng": node.lng
        })

    # Siapkan daftar ruas jalan (Edges) untuk digambar sebagai garis jaringan
    daftar_jalan = []
    sudah_ada = set()
    for asal, tetangga_list in peta_surabaya.adj_list.items():
        for tujuan, jarak in tetangga_list:
            pasangan = tuple(sorted([asal, tujuan]))
            if pasangan not in sudah_ada:
                sudah_ada.add(pasangan)
                node_asal = peta_surabaya.nodes[asal]
                node_tujuan = peta_surabaya.nodes[tujuan]
                daftar_jalan.append({
                    "dari": asal,
                    "ke": tujuan,
                    "jarak": jarak,
                    "koordinat": [
                        [node_asal.lat, node_asal.lng],
                        [node_tujuan.lat, node_tujuan.lng]
                    ]
                })

    return render_template(
        "index.html",
        daftar_lokasi=daftar_lokasi,
        daftar_jalan=daftar_jalan
    )


# =====================================================================
# 2. API HITUNG RUTE: MENERIMA PILIHAN USER -> MENGHITUNG DI PYTHON
# =====================================================================
@app.route("/hitung_rute", methods=["POST"])
def hitung_rute():
    data = request.get_json()
    id_awal = data.get("awal")
    daftar_tujuan = data.get("tujuan", [])

    if not id_awal or len(daftar_tujuan) < 1:
        return jsonify({"error": "Pilih 1 titik awal dan minimal 1 titik tujuan."}), 400

    # Langkah 1 (M5): Cek konektivitas menggunakan BFS & ambil contoh traversal
    validasi = cek_konektivitas_tujuan(peta_surabaya, id_awal, daftar_tujuan)
    urutan_bfs, _, _ = bfs_telusur_dan_rute(peta_surabaya, id_awal)
    urutan_dfs, _ = dfs_telusur(peta_surabaya, id_awal)

    if not validasi["semua_terjangkau"]:
        return jsonify({"error": "Ada tujuan yang tidak terhubung jalan!"}), 400

    # Langkah 2 (M6): Hitung rute Sesuai Urutan dan Otomatis (Greedy)
    hasil_manual = hitung_rute_sesuai_urutan(peta_surabaya, id_awal, daftar_tujuan)
    hasil_greedy = hitung_rute_greedy(peta_surabaya, id_awal, daftar_tujuan)

    # Ubah daftar ID jalur menjadi koordinat [lat, lng] agar bisa digambar di peta
    def ubah_ke_koordinat(daftar_id):
        koordinat = []
        for id_node in daftar_id:
            node = peta_surabaya.nodes[id_node]
            koordinat.append([node.lat, node.lng])
        return koordinat

    hasil_manual["koordinat_jalur"] = ubah_ke_koordinat(hasil_manual["jalur_peta"])
    hasil_greedy["koordinat_jalur"] = ubah_ke_koordinat(hasil_greedy["jalur_peta"])

    selisih_km = round(hasil_manual["total_jarak_km"] - hasil_greedy["total_jarak_km"], 2)

    return jsonify({
        "manual": hasil_manual,
        "greedy": hasil_greedy,
        "selisih_km": selisih_km,
        "info_graf": {
            "bfs": urutan_bfs,
            "dfs": urutan_dfs
        }
    })


if __name__ == "__main__":
    app.run(debug=True)