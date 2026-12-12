# 04 — Design (Perancangan Sistem)

## 1. Arsitektur
Sistem terdiri dari antarmuka CLI, logika aplikasi Python, dan penyimpanan JSON. Mahasiswa memberikan input melalui menu; program memvalidasi dan memproses data, kemudian membaca atau menulis berkas JSON.

## 2. Rancangan Menu Utama
```text
========================================
       MTK CLI - MANAJEMEN TUGAS
========================================
1. Tambah Tugas
2. Lihat Daftar Tugas
3. Ubah Tugas
4. Hapus Tugas
5. Tandai Tugas Selesai
6. Kelola Mata Kuliah
7. Pengingat Tenggat
8. Keluar
========================================
```

## 3. Submenu Lihat Daftar Tugas
```text
1. Berdasarkan Prioritas
2. Berdasarkan Mata Kuliah
3. Tugas Selesai
4. Semua Tugas
0. Kembali ke Menu Utama
```

## 4. Struktur Data
### `tasks.json`
Setiap objek tugas memuat:
- `id`: ID tugas, contoh `T001`.
- `nama_tugas`: nama tugas.
- `mata_kuliah_id`: ID mata kuliah.
- `mata_kuliah`: nama mata kuliah.
- `prioritas`: Tinggi/Sedang/Rendah/Tidak ada/Tidak diketahui.
- `tenggat_waktu`: tanggal format `YYYY-MM-DD`.
- `status`: Belum Selesai atau Selesai.

Contoh:
```json
{
  "id": "T001",
  "nama_tugas": "Contoh Tugas",
  "mata_kuliah_id": "MK001",
  "mata_kuliah": "Contoh Mata Kuliah",
  "prioritas": "Tinggi",
  "tenggat_waktu": "2026-12-15",
  "status": "Belum Selesai"
}
```

### `mata_kuliah.json`
Setiap objek memuat `id` dan `nama`.
```json
{
  "id": "MK001",
  "nama": "Contoh Mata Kuliah"
}
```

## 5. Lokasi File
File program diletakkan di folder `src/`. Program menentukan folder utama proyek sebagai direktori induk dari folder `src`, lalu menggunakan:
- `tasks.json`
- `mata_kuliah.json`

## 6. Fungsi Utama
| Fungsi | Tanggung jawab |
|---|---|
| `muat_json()` / `simpan_json()` | Membaca dan menulis JSON UTF-8. |
| `muat_tugas()` / `simpan_tugas()` | Memuat dan menyimpan daftar tugas. |
| `muat_mata_kuliah()` | Memuat mata kuliah dan mengaitkan data tugas lama dengan ID mata kuliah. |
| `buat_id_baru()` | Membuat ID tugas berikutnya. |
| `buat_id_matkul()` | Membuat ID mata kuliah berikutnya. |
| `hitung_prioritas()` | Menghitung prioritas berdasarkan tenggat dan status. |
| `perbarui_prioritas()` | Memperbarui prioritas seluruh tugas. |
| `tambah_tugas()` | Menambahkan tugas baru. |
| `tampilkan_daftar_tugas()` | Menampilkan submenu daftar tugas dan filter. |
| `ubah_tugas()` | Mengubah informasi tugas. |
| `hapus_tugas()` | Menghapus tugas setelah konfirmasi. |
| `tandai_tugas_selesai()` | Mengubah status menjadi Selesai dan prioritas Tidak ada. |
| `kelola_mata_kuliah()` | Menambah dan menampilkan mata kuliah. |
| `ambil_pengingat_tenggat()` | Mengambil dan mengurutkan tugas dengan selisih hari ≤3. |
| `tampilkan_pengingat_tenggat()` | Menampilkan pengingat dan pilihan kembali 0. |
| `tampilkan_info_awal()` | Menampilkan ringkasan pengingat ketika program dimulai. |
| `main()` | Memuat data dan mengatur menu utama. |

## 7. Aturan Prioritas dan Pengingat

| Kondisi | Prioritas | Masuk pengingat |
|---|---|---|
| Tenggat sudah lewat | Tinggi | Ya |
| Tenggat hari ini | Tinggi | Ya |
| Tenggat 1–3 hari lagi | Tinggi | Ya |
| Tenggat 4–7 hari lagi | Sedang | Tidak |
| Tenggat lebih dari 7 hari | Rendah | Tidak |
| Status Selesai | Tidak ada | Tidak |
| Tenggat tidak valid | Tidak diketahui | Tidak |

Kondisi pengingat pada kode adalah `sisa_hari <= 3`, sehingga semua tanggal yang telah lewat juga termasuk.

## 8. Validasi dan Penanganan Data
- Nama tugas tidak boleh kosong.
- Mata kuliah harus dipilih dari daftar yang tersedia.
- Tanggal harus valid dengan format `YYYY-MM-DD`.
- ID tugas dicari tanpa membedakan huruf besar/kecil.
- Nama mata kuliah duplikat ditolak.
- Data JSON harus berbentuk daftar.
- Jika file JSON belum tersedia, nilai awal yang digunakan adalah daftar kosong.
- Jika JSON tidak dapat dibaca atau rusak, program menampilkan pesan dan berhenti.
