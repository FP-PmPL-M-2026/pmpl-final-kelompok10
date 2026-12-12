# 03 — Use Case

## 1. Aktor
**Mahasiswa** merupakan satu-satunya aktor yang menjalankan MTK CLI melalui terminal.

## 2. Proses Bisnis
1. Mahasiswa menjalankan aplikasi.
2. Sistem membaca `tasks.json` dan `mata_kuliah.json`.
3. Sistem memperbarui prioritas seluruh tugas.
4. Sistem menampilkan ringkasan pengingat saat startup.
5. Mahasiswa memilih fitur melalui menu utama.
6. Mahasiswa dapat menambah, melihat, mengubah, menghapus, atau menandai tugas selesai.
7. Mahasiswa dapat mengelola mata kuliah.
8. Mahasiswa dapat membuka Pengingat Tenggat dan memasukkan 0 untuk kembali.
9. Sistem menyimpan perubahan ke berkas JSON.

## 3. Daftar Use Case

| ID | Use Case | Deskripsi |
|---|---|---|
| UC-01 | Menambahkan Tugas | Mahasiswa memasukkan nama tugas, memilih mata kuliah, dan mengisi tenggat. |
| UC-02 | Melihat Daftar Tugas | Mahasiswa melihat berdasarkan prioritas, mata kuliah, tugas selesai, atau semua tugas. |
| UC-03 | Mengubah Tugas | Mahasiswa memperbarui nama, mata kuliah, atau tenggat berdasarkan ID. |
| UC-04 | Menghapus Tugas | Mahasiswa menghapus tugas setelah konfirmasi. |
| UC-05 | Menandai Tugas Selesai | Mahasiswa mengubah status tugas menjadi Selesai. |
| UC-06 | Mengelola Mata Kuliah | Mahasiswa menambah atau melihat mata kuliah. |
| UC-07 | Melihat Pengingat Tenggat | Mahasiswa melihat tugas belum selesai dengan sisa hari ≤3, termasuk yang terlambat. |
| UC-08 | Keluar | Mahasiswa memilih menu keluar untuk mengakhiri program. |

## 4. Rincian Use Case Pengingat Tenggat
- **Aktor:** Mahasiswa.
- **Prasyarat:** Program berjalan dan data tugas telah dimuat.
- **Alur utama:**
  1. Mahasiswa memilih menu 7.
  2. Sistem memperbarui prioritas dan menyimpan data tugas.
  3. Sistem melewati tugas berstatus Selesai.
  4. Sistem melewati tanggal tenggat yang tidak valid.
  5. Sistem menghitung selisih hari.
  6. Jika selisih ≤3, tugas dimasukkan ke daftar pengingat.
  7. Sistem mengurutkan daftar dari tenggat paling lama terlewat hingga deadline paling dekat.
  8. Sistem menampilkan keterangan terlambat, hari ini, atau jumlah hari lagi.
  9. Mahasiswa memasukkan 0 untuk kembali ke menu utama.
- **Kondisi akhir:** Mahasiswa kembali ke menu utama.

## 5. Filter Lihat Daftar Tugas
Menu Lihat Daftar Tugas menyediakan:
1. Berdasarkan Prioritas (Tinggi, Sedang, Rendah).
2. Berdasarkan Mata Kuliah.
3. Tugas Selesai.
4. Semua Tugas.
5. Kembali ke Menu Utama.

## 6. Aturan Bisnis
- ID tugas berformat T001 dan bertambah otomatis.
- ID mata kuliah berformat MK001 dan bertambah otomatis.
- Prioritas ditentukan otomatis berdasarkan tenggat dan status.
- Tugas selesai tetap disimpan dan memiliki prioritas `Tidak ada`.
- Pengingat memasukkan semua tugas belum selesai dengan selisih hari ≤3.
- Data tugas dan mata kuliah disimpan dalam dua berkas JSON.
