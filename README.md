# Aplikasi Navigasi Multi-Tujuan (Surabaya)

Aplikasi web simulasi navigasi dan optimasi rute pengantaran multi-tujuan berbasis **Python (Flask)** dan **OpenStreetMap (Leaflet.js)**. Proyek ini mengimplementasikan konsep Struktur Data dan Algoritma untuk membandingkan efisiensi jarak tempuh antara rute sesuai urutan input pengguna dengan rute otomatis menggunakan algoritma **Greedy**.

* **Nama:** Henrikus Aryo Dewanto
* **NRP:** 502425105
* **Mata Kuliah:** Struktur Data dan Analisa Algoritma

---

## Video Demonstrasi Aplikasi

*(Hapus baris ini setelah video `.mp4` berhasil di-drag-and-drop ke sini melalui editor GitHub)*

---

## Implementasi Struktur Data & Algoritma

| File / Modul | Konsep Materi | Peran dalam Aplikasi |
| :--- | :--- | :--- |
| `backend/m4_graf_tree.py` | **Graph & Tree** | Menyimpan jaringan 13 lokasi nyata di Surabaya menggunakan *Weighted Undirected Graph* (*Adjacency List* + bobot jarak Haversine) dan struktur `TreeNode` (*parent pointer*) untuk merekonstruksi rute perjalanan. |
| `backend/m5_pencarian.py` | **BFS & DFS** | **BFS** (*Queue*) memvalidasi keterjangkauan seluruh titik tujuan dari titik awal serta mencari rute persimpangan terdikit; **DFS** (*Stack*) menelusuri cabang jaringan jalan secara mendalam. |
| `backend/m6_peta.py` | **Dijkstra & Greedy** | **Dijkstra** menghitung jalur jalan terpendek (km) antar dua persimpangan; **Greedy (*Nearest Neighbor*)** mengurutkan kunjungan multi-tujuan secara otomatis berdasarkan jarak terdekat dari posisi terkini. |
| `app.py` & `templates/index.html` | **Integrasi Web & Peta** | Menghubungkan perhitungan algoritma Python ke antarmuka peta interaktif OpenStreetMap dengan pin bernomor urut (`1, 2, 3`), perbandingan garis rute, dan simulasi kurir (`🏍️`). |

---

## Struktur Direktori

```text
APLIKASI_NAVIGASI_MULTI_TUJUAN/
├── backend/
│   ├── m4_graf_tree.py      # Definisi Graph, TreeNode, dan dataset 13 titik Surabaya
│   ├── m5_pencarian.py      # Algoritma penelusuran BFS dan DFS
│   └── m6_peta.py           # Algoritma jalur terpendek Dijkstra dan optimasi Greedy
├── templates/
│   └── index.html           # Antarmuka web dan visualisasi peta OpenStreetMap
├── app.py                   # Server backend Flask dan endpoint API rute
└── README.md                # Dokumentasi proyek
```

---

## Cara Menjalankan Aplikasi di Komputer Lokal

1. **Clone repositori ini:**
   ```bash
   git clone [https://github.com/henrikusaryo25/aplikasi-navigasi-multi-tujuan.git](https://github.com/henrikusaryo25/aplikasi-navigasi-multi-tujuan.git)
   cd aplikasi-navigasi-multi-tujuan
   ```

2. **Instal pustaka Flask:**
   ```bash
   pip install flask
   ```

3. **Jalankan server aplikasi:**
   ```bash
   python app.py
   ```

4. **Buka aplikasi di browser:**
   Akses tautan `http://127.0.0.1:5000` pada browser.

---

## Fitur Utama & Skenario Pengujian

1. **Interaksi Peta Langsung:** Pengguna memilih 1 titik awal (`🚩`) dan menambahkan minimal 2 titik tujuan melalui menu *dropdown* atau dengan mengklik langsung pin lokasi pada peta Surabaya.
2. **Perbandingan Dua Mode Rute:**
   * **Mode 1 — Sesuai Urutan (Garis Biru Putus-putus):** Menghitung total jarak Dijkstra mengikuti urutan tujuan yang dimasukkan pengguna.
   * **Mode 2 — Otomatis / Greedy (Garis Hijau Tebal):** Menyusun ulang urutan kunjungan secara otomatis untuk meminimalkan jarak tempuh dan memperbarui nomor urut pada pin hijau (`1`, `2`, `3`).
3. **Simulasi Pergerakan Kurir:** Menjalankan animasi ikon kurir (`🏍️`) yang bergerak menyusuri rute optimal Greedy dari titik keberangkatan hingga tujuan terakhir.