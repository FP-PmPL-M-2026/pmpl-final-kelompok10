# 01 — Project Plan

## 1. Tujuan Proyek
MTK CLI dikembangkan sebagai aplikasi Command Line Interface menggunakan Python untuk membantu mahasiswa mencatat, mengelola, dan memantau tugas kuliah berdasarkan mata kuliah, tenggat waktu, prioritas, dan status penyelesaian.

## 2. Tahapan Proyek

| Tahap | Aktivitas | Hasil |
|---|---|---|
| Perencanaan | Menentukan masalah, tujuan, ruang lingkup, dan fitur | Ruang lingkup MTK CLI |
| Analisis kebutuhan | Mendefinisikan kebutuhan fungsional dan nonfungsional | Dokumen requirement |
| Perancangan | Menyusun use case, menu, struktur data, dan fungsi | Dokumen desain |
| Implementasi | Mengembangkan fungsi tugas, mata kuliah, prioritas, dan pengingat | Program Python dan JSON |
| Pengujian | Memeriksa menu, validasi, penyimpanan, prioritas, dan pengingat | Catatan hasil pengujian |
| Finalisasi | Memperbaiki temuan dan menyusun dokumentasi | Program dan laporan akhir |

## 3. Ruang Lingkup
- Menambahkan tugas dengan nama, mata kuliah, dan tenggat.
- Melihat tugas berdasarkan prioritas, mata kuliah, status selesai, atau seluruh tugas.
- Mengubah dan menghapus tugas berdasarkan ID.
- Menandai tugas sebagai selesai tanpa menghapus catatannya.
- Menambah dan melihat daftar mata kuliah.
- Menghitung prioritas secara otomatis.
- Menampilkan ringkasan pengingat saat program dimulai dan menyediakan menu Pengingat Tenggat.
- Menyimpan data pada `tasks.json` dan `mata_kuliah.json`.

## 4. Pengguna
Satu aktor utama, yaitu Mahasiswa sebagai pengguna aplikasi melalui terminal.

## 5. Teknologi
| Komponen | Teknologi |
|---|---|
| Bahasa | Python |
| Antarmuka | Command Line Interface |
| JSON | Pustaka `json` |
| Tanggal | `datetime.date` |
| Lokasi file | `pathlib.Path` |
| Encoding | UTF-8 |

## 6. Penyimpanan
Program berada di folder `src/`. Berdasarkan `Path(__file__).resolve().parent.parent`, kedua berkas data ditempatkan di folder utama proyek:
- `tasks.json`: daftar tugas.
- `mata_kuliah.json`: daftar mata kuliah.

## 7. Kriteria Keberhasilan
1. Program dapat dijalankan melalui terminal.
2. Mahasiswa dapat menambah, melihat, mengubah, menghapus, dan menandai tugas selesai.
3. Mahasiswa dapat mengelola daftar mata kuliah.
4. Prioritas dihitung otomatis sesuai tenggat dan status.
5. Daftar tugas dapat dilihat berdasarkan prioritas, mata kuliah, status selesai, atau seluruh tugas.
6. Pengingat menampilkan tugas belum selesai dengan sisa tenggat ≤3 hari, termasuk yang terlambat.
7. Data dapat dibaca kembali dari berkas JSON.

## 8. Kesimpulan
MTK CLI merupakan aplikasi CLI berbasis Python untuk pengelolaan tugas kuliah dengan prioritas otomatis, pengingat tenggat, identifikasi keterlambatan, dan penyimpanan JSON.
