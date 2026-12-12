# 02 — Requirements Analysis

## 1. Kebutuhan Fungsional

| ID | Kebutuhan |
|---|---|
| FR-01 | Pengguna dapat menambahkan tugas dengan nama, mata kuliah, dan tanggal tenggat. |
| FR-02 | Sistem membuat ID tugas otomatis dengan pola T001, T002, dan seterusnya. |
| FR-03 | Pengguna dapat melihat tugas berdasarkan prioritas, mata kuliah, status selesai, atau seluruh tugas. |
| FR-04 | Pengguna dapat mengubah informasi tugas berdasarkan ID. |
| FR-05 | Pengguna dapat menghapus tugas setelah konfirmasi. |
| FR-06 | Pengguna dapat menandai tugas sebagai Selesai tanpa menghapus catatannya. |
| FR-07 | Pengguna dapat menambah dan melihat daftar mata kuliah dengan ID otomatis. |
| FR-08 | Sistem menghitung prioritas dari tanggal tenggat dan status tugas. |
| FR-09 | Menu Pengingat Tenggat menampilkan tugas belum selesai dengan selisih tenggat ≤3 hari, termasuk yang telah lewat. |
| FR-10 | Menu Pengingat Tenggat menyediakan pilihan 0 untuk kembali ke menu utama. |
| FR-11 | Sistem menyimpan data tugas dan mata kuliah dalam berkas JSON. |

## 2. Aturan Prioritas
Prioritas dihitung dari `(tanggal_tenggat - tanggal_hari_ini).days`:
- Status Selesai: `Tidak ada`.
- Sisa hari ≤3: `Tinggi` (termasuk deadline hari ini dan deadline yang sudah lewat).
- Sisa hari 4–7: `Sedang`.
- Sisa hari >7: `Rendah`.
- Tanggal tenggat tidak valid atau tidak tersedia: `Tidak diketahui`.

## 3. Aturan Pengingat
- Hanya tugas yang belum berstatus Selesai yang dipertimbangkan.
- Tugas dengan sisa hari ≤3 ditampilkan.
- Tidak ada batas bawah pada kondisi pengingat; seluruh tugas terlambat juga masuk.
- Tugas dengan tanggal tidak valid dilewati.
- Hasil diurutkan dari nilai selisih hari terkecil sehingga tugas paling terlambat tampil lebih dahulu.
- Menu pengingat menampilkan keterangan jumlah hari terlambat, hari ini, atau jumlah hari tersisa.
- Pengguna memasukkan `0` untuk kembali ke menu utama.
- Program juga menampilkan ringkasan informasi pengingat saat startup.

## 4. Kebutuhan Nonfungsional
1. Antarmuka berbasis teks dan dijalankan melalui terminal.
2. Program menggunakan Python dan pustaka standar `json`, `datetime`, serta `pathlib`.
3. Data disimpan dalam format JSON dengan encoding UTF-8.
4. Input tanggal menggunakan format `YYYY-MM-DD` dan divalidasi.
5. Kode dibagi ke dalam fungsi-fungsi agar mudah dibaca dan dirawat.
6. Jika file JSON tidak tersedia, fungsi pembacaan menggunakan nilai default berupa daftar kosong.
7. Jika JSON rusak atau tidak dapat dibaca, program menampilkan pesan dan berhenti.

## 5. Data
### `tasks.json`
Atribut tugas: `id`, `nama_tugas`, `mata_kuliah_id`, `mata_kuliah`, `prioritas`, `tenggat_waktu`, `status`.

### `mata_kuliah.json`
Setiap mata kuliah menyimpan atribut `id` dan `nama`.

## 6. Kriteria Penerimaan
- ID tugas dan mata kuliah dibuat otomatis dengan format yang ditentukan.
- Tugas valid tersimpan dan dapat ditampilkan.
- Filter daftar tugas berjalan sesuai pilihan.
- Perubahan deadline memperbarui prioritas.
- Status selesai mengubah prioritas menjadi `Tidak ada`.
- Tugas belum selesai dengan sisa hari ≤3 masuk ke pengingat, termasuk yang terlambat.
- Input tanggal tidak valid ditolak pada proses input.
- Pilihan 0 pada menu pengingat kembali ke menu utama.
