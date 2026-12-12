# 05 — Testing (Pengujian)

## 1. Tujuan
Memastikan perilaku program sesuai dengan kebutuhan dan rancangan yang tercermin pada kode Python.

## 2. Metode
Black Box Testing: memeriksa hasil berdasarkan input dan keluaran program.

## 3. Skenario Pengujian

| ID | Skenario | Hasil yang diharapkan |
|---|---|---|
| TC-01 | Tambah tugas dengan nama, mata kuliah terdaftar, dan tanggal valid | Tugas tersimpan dengan ID baru dan prioritas sesuai tenggat |
| TC-02 | Masukkan tanggal dengan format tidak valid | Program menolak tanggal dan meminta input ulang |
| TC-03 | Lihat tugas berdasarkan prioritas atau mata kuliah | Hanya tugas yang sesuai filter ditampilkan |
| TC-04 | Ubah tenggat suatu tugas | Data tersimpan dan prioritas dihitung ulang |
| TC-05 | Hapus tugas dan jawab y pada konfirmasi | Tugas dihapus dari daftar dan penyimpanan |
| TC-06 | Tandai tugas belum selesai sebagai selesai | Status menjadi Selesai dan prioritas Tidak ada |
| TC-07 | Tenggat tepat hari ini | Tugas tampil di Pengingat Tenggat dan prioritas Tinggi |
| TC-08 | Tenggat 1, 2, atau 3 hari lagi | Tugas tampil di Pengingat Tenggat dan prioritas Tinggi |
| TC-09 | Tenggat sudah lewat | Tugas tampil sebagai terlambat dan prioritas Tinggi |
| TC-10 | Tenggat 4 hari atau lebih ke depan | Tugas tidak tampil di Pengingat Tenggat |
| TC-11 | Tugas berstatus Selesai dengan tenggat dekat atau lewat | Tugas tidak tampil di Pengingat Tenggat |
| TC-12 | Pilih 0 pada menu Pengingat Tenggat | Program kembali ke menu utama |
| TC-13 | Tutup dan jalankan ulang program setelah menyimpan data | Data yang tersimpan tetap dapat dimuat |

## 4. Hasil Pengujian
Kolom hasil aktual harus diisi berdasarkan eksekusi program. Gunakan status:
- **Berhasil:** hasil aktual sesuai hasil yang diharapkan.
- **Gagal:** hasil aktual tidak sesuai.
- **Belum diuji:** skenario belum dijalankan.

Dokumen kode yang diperiksa menunjukkan alur implementasi untuk skenario-skenario di atas, tetapi pemeriksaan kode saja tidak membuktikan bahwa seluruh pengujian terminal telah dijalankan. Karena itu, status aktual tidak diisi otomatis sebagai Berhasil.

## 5. Kesimpulan
Skenario pengujian mencakup pengelolaan tugas, validasi tanggal, filter, prioritas otomatis, pengingat, keterlambatan, status selesai, dan persistensi JSON. Kesimpulan kelulusan ditetapkan setelah pengujian langsung dilakukan dan hasil aktual dicatat.
