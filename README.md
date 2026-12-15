# MTK CLI (Manajemen Tugas Kuliah)

## 1. Deskripsi Proyek

MTK CLI (Manajemen Tugas Kuliah) merupakan aplikasi berbasis Command Line Interface (CLI) yang dikembangkan menggunakan Python untuk membantu mahasiswa mengelola tugas perkuliahan. Aplikasi ini memungkinkan pengguna mencatat, melihat, mengubah, dan menghapus tugas berdasarkan mata kuliah, prioritas, serta tenggat waktu.

MTK CLI juga menyediakan fitur pengingat tenggat yang membantu pengguna mengetahui tugas yang mendekati batas pengumpulan maupun yang telah melewati tenggat.

## 2. Tujuan Proyek

- Mempermudah mahasiswa dalam mengelola tugas perkuliahan.
- Membantu pengguna memantau tenggat pengumpulan tugas.
- Mengorganisasi tugas berdasarkan tingkat prioritas.
- Mengurangi risiko keterlambatan pengumpulan tugas.
- Menyediakan pengelolaan tugas yang sederhana dan mudah digunakan.

## 3. Fitur Utama

### 3.1 Manajemen Tugas
- Menambahkan tugas baru.
- Melihat daftar tugas.
- Mengubah informasi tugas.
- Menghapus tugas.

### 3.2 Manajemen Prioritas
Tugas dikelompokkan menjadi tiga tingkat prioritas:
- Tinggi
- Sedang
- Rendah

Sistem dapat memperbarui prioritas secara otomatis berdasarkan sisa waktu tenggat.

### 3.3 Pengingat Tenggat
Sistem menampilkan:
- Tugas dengan tenggat 0–3 hari lagi.
- Tugas yang telah melewati tenggat.

Tugas dengan sisa tenggat maksimal 3 hari akan mendapatkan prioritas tinggi secara otomatis.

### 3.4 Penyimpanan Data
Data tugas disimpan menggunakan format JSON sehingga data dapat dipertahankan dan dimuat kembali ketika aplikasi dijalankan.

## 4. Teknologi yang Digunakan

| Teknologi | Kegunaan |
|---|---|
| Python | Bahasa pemrograman utama |
| JSON | Penyimpanan data tugas |
| CLI | Antarmuka pengguna |

## 5. Software Design

Pengembangan MTK CLI menggunakan metode **Software Development Life Cycle (SDLC)** dengan pendekatan **Structured Design (Function-Oriented Design)** pada tahap perancangan perangkat lunak.

Pendekatan Structured Design membagi sistem menjadi beberapa fungsi yang memiliki tanggung jawab masing-masing.

### 5.1 Component Design

Sistem terdiri dari lima komponen utama:

1. **User Interface Component** – Mengelola interaksi antara pengguna dan aplikasi.
2. **Task Management Component** – Mengelola penambahan, perubahan, penghapusan, dan penampilan tugas.
3. **Priority Management Component** – Mengatur dan memperbarui prioritas tugas.
4. **Deadline Reminder Component** – Menghitung sisa tenggat dan menampilkan pengingat.
5. **Data Storage Component** – Mengelola pembacaan dan penyimpanan data dalam JSON.

### 5.2 Function-Oriented Design

Fungsi-fungsi utama sistem meliputi:

- `main()` – Mengatur jalannya aplikasi.
- `loadData()` – Memuat data tugas.
- `displayMenu()` – Menampilkan menu utama.
- `addTask()` – Menambahkan tugas.
- `displayTasks()` – Menampilkan daftar tugas.
- `updateTask()` – Mengubah informasi tugas.
- `deleteTask()` – Menghapus tugas.
- `updatePriority()` – Memperbarui prioritas tugas.
- `calculateRemainingDays()` – Menghitung sisa tenggat.
- `displayReminder()` – Menampilkan pengingat tenggat.
- `saveData()` – Menyimpan data tugas.

## 6. Struktur Penyimpanan Data

MTK CLI menggunakan file JSON sebagai media penyimpanan data. Informasi tugas mencakup:

- ID tugas
- Nama tugas
- Mata kuliah
- Tenggat waktu
- Prioritas
- Status tugas

## 7. Cara Menjalankan Program

1. Pastikan Python telah terinstal pada perangkat.
2. Unduh atau salin seluruh file proyek.
3. Buka terminal pada direktori proyek.
4. Jalankan perintah berikut:

```bash
python todo.py
```

5. Aplikasi akan menampilkan menu utama MTK CLI.
6. Pilih menu sesuai kebutuhan.

## 8. Target Pengguna

Aplikasi ini ditujukan bagi mahasiswa yang membutuhkan alat sederhana untuk mencatat, mengorganisasi, dan memantau tugas perkuliahan.

## 9. Pengembangan Selanjutnya

Pengembangan MTK CLI dapat dilakukan dengan menambahkan:
- Fitur pencarian tugas.
- Fitur penyelesaian tugas.
- Pengelompokan tugas berdasarkan mata kuliah.
- Tampilan laporan tugas yang telah dan belum diselesaikan.

---

**MTK CLI – Manajemen Tugas & Tenggat Kuliah**

*Designed to make academic task management simpler and more organized.*
