## 1. Pendahuluan

Dokumen Requirements ini menjelaskan kebutuhan fungsional dan nonfungsional dari MTK CLI (Manajemen Tugas Kuliah). Dokumen ini disusun berdasarkan perencanaan proyek pada tahap sebelumnya dan menjadi acuan dalam pengembangan aplikasi.

## 2. Kebutuhan Pengguna

MTK CLI dirancang untuk membantu mahasiswa dalam:

1. Menambahkan tugas dari berbagai mata kuliah.
2. Melihat seluruh daftar tugas.
3. Mengubah informasi tugas.
4. Menghapus tugas.
5. Mengelompokkan tugas berdasarkan mata kuliah.
6. Mengatur tingkat prioritas tugas.
7. Memantau tenggat waktu tugas.
8. Mendapatkan pengingat tugas yang mendekati tenggat.
9. Mengetahui tugas yang telah melewati tenggat.
10. Menandai tugas yang telah selesai.

## 3. Kebutuhan Fungsional (Functional Requirements)

| ID | Nama Kebutuhan | Deskripsi |
|---|---|---|
| FR-01 | Menambahkan Tugas | Sistem dapat menyimpan tugas baru beserta informasi yang diperlukan. |
| FR-02 | Melihat Daftar Tugas | Sistem dapat menampilkan seluruh tugas yang tersimpan. |
| FR-03 | Mengubah Tugas | Sistem dapat mengubah informasi tugas yang sudah tersimpan. |
| FR-04 | Menghapus Tugas | Sistem dapat menghapus tugas berdasarkan identitas tugas. |
| FR-05 | Mengelola Mata Kuliah | Sistem dapat mencatat dan menampilkan mata kuliah yang berkaitan dengan tugas. |
| FR-06 | Mengatur Prioritas | Sistem dapat menetapkan tingkat prioritas pada setiap tugas. |
| FR-07 | Mengelola Deadline | Sistem dapat mencatat dan menampilkan tanggal tenggat setiap tugas. |
| FR-08 | Menampilkan Pengingat | Sistem dapat menampilkan tugas yang mendekati deadline. |
| FR-09 | Mengidentifikasi Keterlambatan | Sistem dapat mengidentifikasi tugas yang telah melewati deadline. |
| FR-10 | Mengubah Status Tugas | Sistem dapat menandai tugas yang telah selesai. |

### Penjelasan Kebutuhan Fungsional

**FR-01 — Menambahkan Tugas**

Pengguna dapat memasukkan informasi tugas baru berupa nama tugas, mata kuliah, tingkat prioritas, dan tanggal deadline.

**FR-02 — Melihat Daftar Tugas**

Pengguna dapat melihat seluruh tugas yang telah tersimpan beserta informasi masing-masing tugas.

**FR-03 — Mengubah Tugas**

Pengguna dapat memperbarui informasi tugas yang sudah tersimpan.

**FR-04 — Menghapus Tugas**

Pengguna dapat menghapus tugas yang sudah tidak diperlukan berdasarkan identitas tugas.

**FR-05 — Mengelola Mata Kuliah**

Setiap tugas memiliki informasi mata kuliah yang berkaitan dengan tugas tersebut.

**FR-06 — Mengatur Prioritas**

Pengguna dapat menentukan tingkat prioritas tugas, yaitu Tinggi, Sedang, atau Rendah.

**FR-07 — Mengelola Deadline**

Pengguna dapat menentukan dan melihat tanggal pengumpulan setiap tugas.

**FR-08 — Menampilkan Pengingat**

Sistem memeriksa tenggat tugas ketika aplikasi dijalankan. Tugas yang memiliki deadline dalam rentang satu sampai tiga hari ke depan akan ditampilkan sebagai pengingat. Tugas dengan deadline hari ini ditampilkan secara khusus sebagai Deadline Hari Ini.

**FR-09 — Mengidentifikasi Keterlambatan**

Sistem mengidentifikasi tugas yang deadline-nya telah terlewati dan menampilkannya sebagai Terlambat.

**FR-10 — Mengubah Status Tugas**

Pengguna dapat mengubah status tugas menjadi Selesai setelah tugas dikerjakan.

## 4. Kebutuhan Nonfungsional (Non-Functional Requirements)

| ID | Aspek | Kebutuhan |
|---|---|---|
| NFR-01 | Usability | Aplikasi memiliki menu dan instruksi yang mudah dipahami. |
| NFR-02 | Reliability | Aplikasi dapat menjalankan fitur tanpa menyebabkan kehilangan atau kerusakan data. |
| NFR-03 | Data Persistence | Data tugas tetap tersedia ketika aplikasi ditutup dan dijalankan kembali. |
| NFR-04 | Performance | Aplikasi dapat menampilkan daftar tugas dan pengingat secara responsif. |
| NFR-05 | Compatibility | Aplikasi dapat dijalankan menggunakan Python pada lingkungan terminal yang mendukung. |
| NFR-06 | Input Validation | Aplikasi dapat memvalidasi masukan pengguna dan menangani input yang tidak sesuai. |
| NFR-07 | Maintainability | Struktur program dibuat terorganisasi sehingga mudah dipahami dan dikembangkan. |

## 5. Data yang Dikelola

| Data | Keterangan | Contoh |
|---|---|---|
| ID Tugas | Identitas unik setiap tugas | T001 |
| Nama Tugas | Nama atau judul tugas | Laporan Praktikum |
| Mata Kuliah | Mata kuliah asal tugas | Dasar Pemrograman |
| Prioritas | Tingkat kepentingan tugas | Tinggi |
| Deadline | Tanggal pengumpulan | 15-12-2026 |
| Status | Kondisi penyelesaian tugas | Belum Selesai |

## 6. Aturan Bisnis (Business Rules)

| ID | Aturan | Ketentuan |
|---|---|---|
| BR-01 | Identitas Tugas | Setiap tugas memiliki ID yang unik. |
| BR-02 | Kelengkapan Data | Setiap tugas harus memiliki nama, mata kuliah, prioritas, dan deadline. |
| BR-03 | Prioritas | Setiap tugas memiliki satu tingkat prioritas: Tinggi, Sedang, atau Rendah. |
| BR-04 | Pengingat | Pengingat ditampilkan untuk tugas dengan deadline satu sampai tiga hari ke depan. |
| BR-05 | Deadline Hari Ini | Tugas dengan deadline pada tanggal hari ini ditampilkan sebagai Deadline Hari Ini. |
| BR-06 | Keterlambatan | Tugas yang deadline-nya telah terlewati diidentifikasi sebagai Terlambat. |
| BR-07 | Status Selesai | Tugas yang telah selesai dapat ditandai sebagai Selesai dan tidak ditampilkan dalam pengingat. |
| BR-08 | Penyimpanan | Data tugas tetap tersedia setelah aplikasi ditutup. |

## 7. Kriteria Penerimaan (Acceptance Criteria)

| ID | Kriteria Penerimaan |
|---|---|
| FR-01 | Pengguna berhasil menambahkan tugas dengan data valid. |
| FR-02 | Sistem menampilkan seluruh tugas yang tersimpan. |
| FR-03 | Pengguna berhasil memperbarui informasi tugas. |
| FR-04 | Tugas yang dipilih berhasil dihapus. |
| FR-05 | Setiap tugas menampilkan mata kuliah yang sesuai. |
| FR-06 | Pengguna dapat menetapkan salah satu dari tiga tingkat prioritas. |
| FR-07 | Deadline tugas tersimpan dan ditampilkan dengan benar. |
| FR-08 | Tugas dengan deadline satu sampai tiga hari ke depan muncul sebagai pengingat. |
| FR-09 | Tugas yang melewati deadline ditandai sebagai Terlambat. |
| FR-10 | Pengguna berhasil mengubah status tugas menjadi Selesai. |

## 8. Batasan dan Asumsi Sistem

1. Aplikasi hanya digunakan melalui terminal.
2. Aplikasi ditujukan untuk penggunaan pribadi oleh mahasiswa.
3. Pengingat ditampilkan ketika aplikasi dijalankan.
4. Pengingat menggunakan tanggal sistem komputer.
5. Aplikasi tidak membutuhkan koneksi internet untuk menjalankan fungsi utamanya.
6. Mekanisme penyimpanan data ditentukan pada tahap Design.
7. Pengembangan awal berfokus pada pengelolaan tugas akademik.

## 9. Kesimpulan

Berdasarkan analisis kebutuhan, MTK CLI memiliki 10 kebutuhan fungsional, 7 kebutuhan nonfungsional, dan 8 aturan bisnis.

Kebutuhan tersebut mencakup pengelolaan tugas, mata kuliah, prioritas, deadline, pengingat, identifikasi keterlambatan, serta status penyelesaian tugas.

Dokumen ini menjadi dasar dalam menyusun Use Case Diagram dan deskripsi skenario pada tahap pengembangan berikutnya.