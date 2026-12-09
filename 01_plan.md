
## 1. Identitas Proyek

| Aspek | Keterangan |
|---|---|
| Nama Proyek | MTK CLI (Manajemen Tugas Kuliah) |
| Jenis Aplikasi | Command Line Interface (CLI) |
| Bahasa Pemrograman | Python |
| Bidang | Manajemen Tugas Akademik |
| Jumlah Anggota | 2 Orang |
| Target Pengguna | Mahasiswa |

## 2. Latar Belakang

Mahasiswa sering kali memiliki berbagai tugas dari mata kuliah yang berbeda dengan tingkat prioritas dan tenggat waktu pengumpulan yang beragam.

Pengelolaan tugas yang hanya dilakukan secara manual dapat menyebabkan mahasiswa kesulitan dalam mengorganisasi tugas, menentukan tugas yang harus dikerjakan terlebih dahulu, serta memantau tenggat waktu pengumpulan. Akibatnya, terdapat kemungkinan mahasiswa melewatkan tenggat waktu atau tidak menyelesaikan tugas sesuai jadwal.

Untuk mengatasi permasalahan tersebut, diperlukan sebuah aplikasi sederhana berbasis Command Line Interface (CLI) yang dapat membantu mahasiswa mengelola tugas akademik secara lebih terstruktur.

MTK CLI dirancang sebagai aplikasi yang memungkinkan mahasiswa mengelola daftar tugas berdasarkan mata kuliah, tingkat prioritas, dan tanggal tenggat. Aplikasi ini juga menyediakan fitur pengingat untuk membantu mahasiswa mengetahui tugas yang mendekati tenggat waktu.

## 3. Tujuan Proyek

Proyek ini memiliki beberapa tujuan, yaitu:

1. Membantu mahasiswa mencatat dan mengelola tugas dari berbagai mata kuliah.
2. Mempermudah mahasiswa dalam mengelompokkan tugas berdasarkan tingkat prioritas.
3. Membantu mahasiswa memantau tenggat waktu setiap tugas.
4. Memberikan informasi mengenai tugas yang mendekati tenggat waktu.
5. Menyediakan sistem pengelolaan tugas yang sederhana melalui terminal menggunakan bahasa pemrograman Python.

## 4. Target Pengguna

Target utama aplikasi MTK CLI adalah mahasiswa yang memiliki berbagai tugas akademik dari beberapa mata kuliah dalam satu semester.

Karakteristik target pengguna meliputi:

- Mengambil beberapa mata kuliah dalam satu semester.
- Memiliki tugas dengan tenggat waktu yang berbeda-beda.
- Membutuhkan pengelolaan tugas berdasarkan tingkat prioritas.
- Membutuhkan informasi mengenai tugas yang segera mencapai tenggat waktu.

## 5. Gambaran Umum Aplikasi

MTK CLI merupakan aplikasi berbasis terminal yang dirancang untuk membantu mahasiswa mengelola daftar tugas akademik dalam satu tempat.

Aplikasi ini berfokus pada pengelolaan informasi tugas yang meliputi:

- Nama tugas.
- Nama mata kuliah.
- Tingkat prioritas.
- Tanggal tenggat pengumpulan.

Selain itu, MTK CLI direncanakan memiliki fitur pengingat yang akan menampilkan informasi apabila terdapat tugas yang mendekati tenggat waktu ketika pengguna menjalankan aplikasi.

Tugas dengan tenggat waktu maksimal tiga hari ke depan akan diidentifikasi sebagai tugas yang mendekati tenggat. Aplikasi juga akan membedakan tugas yang telah melewati tenggat waktu.

## 6. Ruang Lingkup Proyek

### 6.1. Batasan Fitur (In Scope)

Fitur yang termasuk dalam ruang lingkup pengembangan MTK CLI adalah:

- Pengelolaan daftar tugas akademik.
- Pengelompokan tugas berdasarkan mata kuliah.
- Pengelompokan tugas berdasarkan tingkat prioritas.
- Pencatatan tanggal tenggat setiap tugas.
- Pemantauan tugas yang mendekati tenggat waktu.
- Penampilan pengingat ketika aplikasi dijalankan.
- Penggunaan aplikasi melalui antarmuka terminal.

### 6.2. Di Luar Ruang Lingkup (Out of Scope)

Fitur yang tidak termasuk dalam pengembangan awal MTK CLI adalah:

- Aplikasi berbasis website atau perangkat mobile.
- Sinkronisasi dengan Google Calendar.
- Kolaborasi tugas antarmahasiswa secara daring.
- Pengiriman notifikasi melalui WhatsApp atau email.
- Integrasi dengan sistem informasi akademik kampus.

## 7. Teknologi yang Digunakan

| Komponen | Teknologi |
|---|---|
| Bahasa Pemrograman | Python |
| Antarmuka Pengguna | Command Line Interface |
| Pengelolaan Tanggal | Modul datetime Python |
| Penyimpanan Data | Ditentukan pada tahap Design |
| Version Control | Git dan GitHub |

Mekanisme penyimpanan data akan ditentukan pada tahap Design dengan mempertimbangkan kebutuhan dan karakteristik aplikasi.

## 8. Pembagian Tanggung Jawab Tim

Proyek MTK CLI akan dikembangkan oleh dua orang anggota dengan pembagian tanggung jawab awal sebagai berikut:

| Anggota | Tanggung Jawab |
|---|---|
| Anggota 1 | Dokumentasi proyek dan pengembangan modul pengelolaan tugas |
| Anggota 2 | Perancangan sistem, pengembangan modul pengingat, dan pengujian |

Kedua anggota tetap bertanggung jawab dalam memahami keseluruhan sistem, mengintegrasikan kode program, melakukan pemeriksaan, serta memastikan aplikasi memenuhi tujuan proyek.

## 9. Kriteria Keberhasilan

Proyek MTK CLI dianggap berhasil apabila memenuhi kriteria berikut:

1. Aplikasi dapat dijalankan melalui terminal.
2. Pengguna dapat mengelola daftar tugas akademik.
3. Tugas dapat dikelompokkan berdasarkan mata kuliah, tingkat prioritas, dan tenggat waktu.
4. Aplikasi dapat mengidentifikasi tugas yang mendekati tenggat waktu.
5. Aplikasi dapat membedakan tugas yang telah melewati tenggat waktu.
6. Aplikasi memiliki alur penggunaan yang jelas dan mudah dipahami.
7. Implementasi aplikasi sesuai dengan dokumentasi perancangan dan dapat melalui proses pengujian.

## 10. Keputusan Awal Proyek

Beberapa keputusan awal yang telah ditetapkan dalam tahap perencanaan adalah:

| Aspek | Keputusan |
|---|---|
| Jenis Aplikasi | Command Line Interface |
| Bahasa Pemrograman | Python |
| Mekanisme Pengingat | Ditampilkan ketika aplikasi dijalankan |
| Batas Pengingat | Maksimal 3 hari sebelum tenggat |
| Identifikasi Keterlambatan | Tugas yang melewati tenggat harus dapat dibedakan |
| Penyimpanan Data | Ditentukan pada tahap Design |

## 11. Kesimpulan Perencanaan

MTK CLI direncanakan sebagai aplikasi manajemen tugas akademik sederhana yang bertujuan membantu mahasiswa mengorganisasi tugas, mengatur tingkat prioritas, dan memantau tenggat waktu pengumpulan.

Pengembangan aplikasi akan mengikuti tahapan pengembangan perangkat lunak yang telah ditentukan, yaitu perencanaan, analisis kebutuhan, pemodelan use case, perancangan sistem, implementasi, dan pengujian.

Setiap tahapan akan menggunakan hasil dari tahapan sebelumnya untuk memastikan kesesuaian antara kebutuhan, perancangan, implementasi, dan pengujian aplikasi.