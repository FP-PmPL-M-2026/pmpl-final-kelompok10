import json
from datetime import date
from pathlib import Path

# Simpan todo.py di folder src/. File data berada di folder utama proyek.
DATA_DIR = Path(__file__).resolve().parent.parent
DATA_FILE = DATA_DIR / "tasks.json"
COURSE_FILE = DATA_DIR / "mata_kuliah.json"

STATUS_BELUM_SELESAI = "Belum Selesai"
STATUS_SELESAI = "Selesai"
PRIORITAS_VALID = ["Tinggi", "Sedang", "Rendah"]


def muat_json(path, default):
    if not path.exists():
        return default
    try:
        with open(path, "r", encoding="utf-8") as file:
            data = json.load(file)
        return data
    except (json.JSONDecodeError, OSError) as error:
        print(f"Gagal membaca {path.name}: {error}")
        raise SystemExit


def simpan_json(path, data):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", encoding="utf-8") as file:
        json.dump(data, file, indent=4, ensure_ascii=False)


def muat_tugas():
    data = muat_json(DATA_FILE, [])
    if not isinstance(data, list):
        print("Format tasks.json tidak valid: data harus berupa daftar.")
        raise SystemExit
    return data


def simpan_tugas(daftar_tugas):
    simpan_json(DATA_FILE, daftar_tugas)


def muat_mata_kuliah(daftar_tugas):
    """Muat daftar mata kuliah dan migrasikan nama matkul lama secara otomatis."""
    data = muat_json(COURSE_FILE, [])
    if not isinstance(data, list):
        print("Format mata_kuliah.json tidak valid.")
        raise SystemExit

    # Pastikan data lama yang hanya menyimpan nama matkul tetap bisa digunakan.
    nama_terdaftar = {item.get("nama", "").strip().casefold(): item.get("id") for item in data}
    nomor = 0
    for item in data:
        kode = item.get("id", "")
        if kode.startswith("MK") and kode[2:].isdigit():
            nomor = max(nomor, int(kode[2:]))

    berubah = False
    for tugas in daftar_tugas:
        nama = str(tugas.get("mata_kuliah", "")).strip()
        if not nama:
            continue
        key = nama.casefold()
        if key not in nama_terdaftar:
            nomor += 1
            kode = f"MK{nomor:03d}"
            data.append({"id": kode, "nama": nama})
            nama_terdaftar[key] = kode
            berubah = True
        kode = nama_terdaftar[key]
        if tugas.get("mata_kuliah_id") != kode:
            tugas["mata_kuliah_id"] = kode
            berubah = True

    if berubah or not COURSE_FILE.exists():
        simpan_json(COURSE_FILE, data)
        simpan_tugas(daftar_tugas)
    return data


def simpan_mata_kuliah(daftar_mata_kuliah):
    simpan_json(COURSE_FILE, daftar_mata_kuliah)


def buat_id_baru(daftar_tugas):
    nomor_terbesar = 0
    for tugas in daftar_tugas:
        kode = tugas.get("id", "")
        if kode.startswith("T") and kode[1:].isdigit():
            nomor_terbesar = max(nomor_terbesar, int(kode[1:]))
    return f"T{nomor_terbesar + 1:03d}"


def buat_id_matkul(daftar_mata_kuliah):
    nomor_terbesar = 0
    for matkul in daftar_mata_kuliah:
        kode = matkul.get("id", "")
        if kode.startswith("MK") and kode[2:].isdigit():
            nomor_terbesar = max(nomor_terbesar, int(kode[2:]))
    return f"MK{nomor_terbesar + 1:03d}"


def cari_tugas(daftar_tugas, id_tugas):
    for tugas in daftar_tugas:
        if tugas.get("id", "").upper() == id_tugas.upper():
            return tugas
    return None


def cari_matkul(daftar_mata_kuliah, id_matkul):
    for matkul in daftar_mata_kuliah:
        if matkul.get("id", "").upper() == id_matkul.upper():
            return matkul
    return None


def nama_matkul_tugas(tugas, daftar_mata_kuliah):
    kode = tugas.get("mata_kuliah_id")
    matkul = cari_matkul(daftar_mata_kuliah, kode or "")
    if matkul:
        return matkul["nama"]
    # Kompatibilitas dengan data lama bila ID matkul belum tersedia.
    return tugas.get("mata_kuliah", "Belum ditentukan")


def hitung_prioritas(tugas):
    if tugas.get("status") == STATUS_SELESAI:
        return "Tidak ada"
    try:
        tenggat = date.fromisoformat(tugas["tenggat_waktu"])
    except (KeyError, TypeError, ValueError):
        return "Tidak diketahui"
    sisa_hari = (tenggat - date.today()).days
    if sisa_hari <= 3:
        return "Tinggi"
    if sisa_hari <= 7:
        return "Sedang"
    return "Rendah"


def perbarui_prioritas(daftar_tugas):
    for tugas in daftar_tugas:
        tugas["prioritas"] = hitung_prioritas(tugas)


def tampilkan_satu_tugas(tugas, daftar_mata_kuliah):
    print(f"ID             : {tugas.get('id', '-')}")
    print(f"Nama Tugas     : {tugas.get('nama_tugas', '-')}")
    print(f"Mata Kuliah    : {tugas.get('mata_kuliah_id', '-')} - {nama_matkul_tugas(tugas, daftar_mata_kuliah)}")
    print(f"Prioritas      : {hitung_prioritas(tugas)}")
    print(f"Tenggat Waktu  : {tugas.get('tenggat_waktu', '-')}")
    print(f"Status         : {tugas.get('status', STATUS_BELUM_SELESAI)}")
    print("-" * 55)


def tampilkan_daftar_matkul(daftar_mata_kuliah):
    print("\n========== DAFTAR MATA KULIAH ==========")
    if not daftar_mata_kuliah:
        print("Belum ada mata kuliah.")
        return
    for matkul in sorted(daftar_mata_kuliah, key=lambda item: item.get("id", "")):
        print(f"{matkul['id']}  |  {matkul['nama']}")


def pilih_matkul(daftar_mata_kuliah, pesan="Masukkan ID mata kuliah"):
    if not daftar_mata_kuliah:
        print("Belum ada mata kuliah. Tambahkan mata kuliah terlebih dahulu.")
        return None
    tampilkan_daftar_matkul(daftar_mata_kuliah)
    while True:
        masukan = input(f"{pesan} (masukkan 0 untuk batal): ").strip()
        if masukan == "0":
            return None
        matkul = cari_matkul(daftar_mata_kuliah, masukan)
        if matkul:
            return matkul
        print("ID mata kuliah tidak ditemukan. Silakan lihat daftar ID di atas.")


def input_tanggal(pesan, tanggal_lama=None):
    while True:
        if tanggal_lama:
            masukan = input(f"{pesan} (sebelumnya: {tanggal_lama}; Enter untuk tetap, 0 untuk batal): ").strip()
            if masukan == "":
                return tanggal_lama
            if masukan == "0":
                return None
        else:
            masukan = input(f"{pesan} (format YYYY-MM-DD): ").strip()
            if masukan == "0":
                return None
            if masukan == "":
                print("Tanggal tidak boleh kosong. Masukkan tanggal atau 0 untuk batal.")
                continue
        try:
            return date.fromisoformat(masukan).isoformat()
        except ValueError:
            print("Tanggal tidak valid. Gunakan format YYYY-MM-DD.")


def tambah_tugas(daftar_tugas, daftar_mata_kuliah):
    print("\n========== TAMBAH TUGAS ==========")
    print("Masukkan angka 0 pada isian untuk membatalkan dan kembali ke menu utama.")
    nama = input("Nama tugas (0 untuk batal): ").strip()
    if nama == "0" or not nama:
        print("Penambahan tugas dibatalkan.")
        return

    matkul = pilih_matkul(daftar_mata_kuliah)
    if matkul is None:
        print("Penambahan tugas dibatalkan.")
        return

    tenggat = input_tanggal("Tenggat waktu")
    if tenggat is None:
        print("Penambahan tugas dibatalkan.")
        return

    tugas = {
        "id": buat_id_baru(daftar_tugas),
        "nama_tugas": nama,
        "mata_kuliah_id": matkul["id"],
        "mata_kuliah": matkul["nama"],
        "prioritas": "",
        "tenggat_waktu": tenggat,
        "status": STATUS_BELUM_SELESAI,
    }
    tugas["prioritas"] = hitung_prioritas(tugas)
    daftar_tugas.append(tugas)
    simpan_tugas(daftar_tugas)
    print(f"Tugas berhasil ditambahkan dengan ID {tugas['id']}.")


def tampilkan_semua_tugas(daftar_tugas, daftar_mata_kuliah):
    if not daftar_tugas:
        print("Tidak ada tugas pada kategori ini.")
        return
    for tugas in daftar_tugas:
        tampilkan_satu_tugas(tugas, daftar_mata_kuliah)


def lihat_berdasarkan_prioritas(daftar_tugas, daftar_mata_kuliah):
    opsi = {"1": "Tinggi", "2": "Sedang", "3": "Rendah"}
    while True:
        print("\n--- FILTER PRIORITAS ---")
        print("1. Tinggi\n2. Sedang\n3. Rendah\n0. Kembali")
        pilihan = input("Pilih prioritas: ").strip()
        if pilihan == "0":
            return
        if pilihan not in opsi:
            print("Pilihan tidak valid.")
            continue
        perbarui_prioritas(daftar_tugas)
        terpilih = [t for t in daftar_tugas if t.get("status") != STATUS_SELESAI and hitung_prioritas(t) == opsi[pilihan]]
        print(f"\n========== PRIORITAS {opsi[pilihan].upper()} ==========")
        tampilkan_semua_tugas(terpilih, daftar_mata_kuliah)
        input("Tekan Enter untuk kembali ke filter...")


def lihat_berdasarkan_matkul(daftar_tugas, daftar_mata_kuliah):
    while True:
        matkul = pilih_matkul(daftar_mata_kuliah, "Pilih ID mata kuliah")
        if matkul is None:
            return
        terpilih = [t for t in daftar_tugas if t.get("mata_kuliah_id") == matkul["id"] and t.get("status") != STATUS_SELESAI]
        print(f"\n========== TUGAS {matkul['id']} - {matkul['nama']} ==========")
        tampilkan_semua_tugas(terpilih, daftar_mata_kuliah)
        input("Tekan Enter untuk kembali ke daftar mata kuliah...")
        # Setelah satu mata kuliah, pengguna dapat memilih matkul lain atau Enter untuk kembali.
        lanjut = input("Lihat mata kuliah lain? (y/n): ").strip().lower()
        if lanjut != "y":
            return


def lihat_tugas_selesai(daftar_tugas, daftar_mata_kuliah):
    print("\n========== TUGAS SELESAI ==========")
    selesai = [t for t in daftar_tugas if t.get("status") == STATUS_SELESAI]
    tampilkan_semua_tugas(selesai, daftar_mata_kuliah)
    input("Tekan Enter untuk kembali...")


def tampilkan_daftar_tugas(daftar_tugas, daftar_mata_kuliah):
    while True:
        print("\n========== LIHAT DAFTAR TUGAS ==========")
        print("1. Berdasarkan Prioritas")
        print("2. Berdasarkan Mata Kuliah")
        print("3. Tugas Selesai")
        print("4. Semua Tugas")
        print("0. Kembali ke Menu Utama")
        pilihan = input("Pilih tampilan: ").strip()
        if pilihan == "0":
            return
        if pilihan == "1":
            lihat_berdasarkan_prioritas(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "2":
            lihat_berdasarkan_matkul(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "3":
            lihat_tugas_selesai(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "4":
            print("\n========== SEMUA TUGAS ==========")
            tampilkan_semua_tugas(daftar_tugas, daftar_mata_kuliah)
            input("Tekan Enter untuk kembali...")
        else:
            print("Pilihan tidak valid.")


def ubah_tugas(daftar_tugas, daftar_mata_kuliah):
    print("\n========== UBAH TUGAS ==========")
    tampilkan_semua_tugas(daftar_tugas, daftar_mata_kuliah)
    id_tugas = input("Masukkan ID tugas (Enter untuk kembali): ").strip()
    if not id_tugas:
        return
    tugas = cari_tugas(daftar_tugas, id_tugas)
    if tugas is None:
        print("ID tugas tidak ditemukan.")
        return

    nama_lama = tugas.get("nama_tugas", "")
    nama_baru = input(f"Nama tugas (sebelumnya: {nama_lama}): ").strip()
    if nama_baru == "0":
        print("Perubahan dibatalkan.")
        return

    print(f"Mata kuliah sebelumnya: {tugas.get('mata_kuliah_id', '-')} - {nama_matkul_tugas(tugas, daftar_mata_kuliah)}")
    matkul_baru = input("ID mata kuliah baru (kosong untuk tetap): ").strip()
    if matkul_baru == "0":
        print("Perubahan dibatalkan.")
        return
    matkul = None
    if matkul_baru:
        matkul = cari_matkul(daftar_mata_kuliah, matkul_baru)
        if not matkul:
            print("ID mata kuliah tidak ditemukan. Perubahan dibatalkan.")
            return

    tenggat_baru = input_tanggal("Tenggat waktu", tugas.get("tenggat_waktu"))
    if tenggat_baru is None:
        print("Perubahan dibatalkan.")
        return

    if nama_baru:
        tugas["nama_tugas"] = nama_baru
    if matkul:
        tugas["mata_kuliah_id"] = matkul["id"]
        tugas["mata_kuliah"] = matkul["nama"]
    tugas["tenggat_waktu"] = tenggat_baru
    tugas["prioritas"] = hitung_prioritas(tugas)
    simpan_tugas(daftar_tugas)
    print("Informasi tugas berhasil diperbarui.")


def hapus_tugas(daftar_tugas, daftar_mata_kuliah):
    print("\n========== HAPUS TUGAS ==========")
    tampilkan_semua_tugas(daftar_tugas, daftar_mata_kuliah)
    id_tugas = input("Masukkan ID tugas (Enter untuk kembali): ").strip()
    if not id_tugas:
        return
    tugas = cari_tugas(daftar_tugas, id_tugas)
    if tugas is None:
        print("ID tugas tidak ditemukan.")
        return
    konfirmasi = input(f"Hapus '{tugas['nama_tugas']}'? (y/n): ").strip().lower()
    if konfirmasi == "y":
        daftar_tugas.remove(tugas)
        simpan_tugas(daftar_tugas)
        print("Tugas berhasil dihapus.")
    else:
        print("Penghapusan dibatalkan.")


def tandai_tugas_selesai(daftar_tugas, daftar_mata_kuliah):
    print("\n========== TANDAI TUGAS SELESAI ==========")
    belum = [t for t in daftar_tugas if t.get("status") != STATUS_SELESAI]
    tampilkan_semua_tugas(belum, daftar_mata_kuliah)
    id_tugas = input("Masukkan ID tugas (Enter untuk kembali): ").strip()
    if not id_tugas:
        return
    tugas = cari_tugas(belum, id_tugas)
    if tugas is None:
        print("ID tidak ditemukan atau tugas sudah selesai.")
        return
    konfirmasi = input(f"Tandai '{tugas['nama_tugas']}' sebagai selesai? (y/n): ").strip().lower()
    if konfirmasi != "y":
        print("Proses dibatalkan.")
        return
    # Hanya ubah status. Jangan menghapus tugas dari daftar.
    tugas["status"] = STATUS_SELESAI
    tugas["prioritas"] = "Tidak ada"
    simpan_tugas(daftar_tugas)
    print("Tugas tetap tersimpan dan statusnya berubah menjadi Selesai.")


def kelola_mata_kuliah(daftar_mata_kuliah):
    while True:
        print("\n========== KELOLA MATA KULIAH ==========")
        print("1. Tambah Mata Kuliah")
        print("2. Lihat Daftar ID dan Nama Mata Kuliah")
        print("0. Kembali ke Menu Utama")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            return
        if pilihan == "1":
            nama = input("Nama mata kuliah (Enter untuk batal): ").strip()
            if not nama:
                print("Penambahan dibatalkan.")
                continue
            if any(m.get("nama", "").casefold() == nama.casefold() for m in daftar_mata_kuliah):
                print("Mata kuliah tersebut sudah terdaftar.")
                continue
            matkul = {"id": buat_id_matkul(daftar_mata_kuliah), "nama": nama}
            daftar_mata_kuliah.append(matkul)
            simpan_mata_kuliah(daftar_mata_kuliah)
            print(f"Mata kuliah berhasil ditambahkan dengan ID {matkul['id']}.")
        elif pilihan == "2":
            tampilkan_daftar_matkul(daftar_mata_kuliah)
            input("Tekan Enter untuk kembali...")
        else:
            print("Pilihan tidak valid.")


def ambil_pengingat_tenggat(daftar_tugas):
    """Ambil tugas belum selesai yang tenggatnya 0-3 hari lagi atau sudah lewat."""
    hari_ini = date.today()
    hasil = []

    for tugas in daftar_tugas:
        if tugas.get("status") == STATUS_SELESAI:
            continue

        try:
            tenggat = date.fromisoformat(tugas["tenggat_waktu"])
        except (KeyError, TypeError, ValueError):
            continue

        sisa_hari = (tenggat - hari_ini).days
        if sisa_hari <= 3:
            hasil.append((tugas, sisa_hari))

    # Urutkan berdasarkan tenggat paling dekat; tugas terlambat muncul lebih dulu.
    hasil.sort(key=lambda item: item[1])
    return hasil


def tampilkan_pengingat_tenggat(daftar_tugas, daftar_mata_kuliah):
    """Tampilkan pengingat dan sediakan pilihan kembali ke menu utama."""
    while True:
        perbarui_prioritas(daftar_tugas)
        simpan_tugas(daftar_tugas)
        pengingat = ambil_pengingat_tenggat(daftar_tugas)

        print("\n========== PENGINGAT TENGGAT ==========")
        if not pengingat:
            print("Tidak ada tugas yang tenggatnya 0-3 hari lagi atau sudah terlambat.")
        else:
            for tugas, sisa_hari in pengingat:
                if sisa_hari < 0:
                    keterangan = f"Terlambat {abs(sisa_hari)} hari"
                elif sisa_hari == 0:
                    keterangan = "Tenggat hari ini (0 hari lagi)"
                else:
                    keterangan = f"{sisa_hari} hari lagi"

                print(f"\nID          : {tugas.get('id', '-')}")
                print(f"Nama Tugas  : {tugas.get('nama_tugas', '-')}")
                print(f"Mata Kuliah : {nama_matkul_tugas(tugas, daftar_mata_kuliah)}")
                print(f"Tenggat     : {tugas.get('tenggat_waktu', '-')}")
                print(f"Keterangan  : {keterangan}")
                print("Prioritas   : Tinggi")
                print("-" * 45)

        print("0. Kembali ke Menu Utama")
        pilihan = input("Pilih menu: ").strip()
        if pilihan == "0":
            return
        print("Pilihan tidak valid. Masukkan 0 untuk kembali.")


def tampilkan_info_awal(daftar_tugas):
    """Tampilkan ringkasan pengingat saat program pertama kali dijalankan."""
    perbarui_prioritas(daftar_tugas)
    pengingat = ambil_pengingat_tenggat(daftar_tugas)

    print("\n========== INFORMASI TUGAS ==========")
    print("[PENGINGAT TENGGAT: 0-3 HARI LAGI ATAU TERLAMBAT]")
    if not pengingat:
        print("Tidak ada tugas yang perlu diingatkan.")
        return

    for tugas, sisa_hari in pengingat:
        if sisa_hari < 0:
            keterangan = f"Terlambat {abs(sisa_hari)} hari"
        elif sisa_hari == 0:
            keterangan = "0 hari lagi (hari ini)"
        else:
            keterangan = f"{sisa_hari} hari lagi"
        print(f"- {tugas.get('id')} | {tugas.get('nama_tugas')} | {keterangan} | Prioritas: Tinggi")


def tampilkan_menu():
    print("\n========================================")
    print("       MTK CLI - MANAJEMEN TUGAS")
    print("========================================")
    print("1. Tambah Tugas")
    print("2. Lihat Daftar Tugas")
    print("3. Ubah Tugas")
    print("4. Hapus Tugas")
    print("5. Tandai Tugas Selesai")
    print("6. Kelola Mata Kuliah")
    print("7. Pengingat Tenggat")
    print("8. Keluar")
    print("========================================")


def main():
    daftar_tugas = muat_tugas()
    daftar_mata_kuliah = muat_mata_kuliah(daftar_tugas)
    perbarui_prioritas(daftar_tugas)
    simpan_tugas(daftar_tugas)
    print("Selamat datang di MTK CLI!")
    tampilkan_info_awal(daftar_tugas)

    while True:
        tampilkan_menu()
        pilihan = input("Pilih menu (1-8): ").strip()
        if pilihan == "1":
            tambah_tugas(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "2":
            perbarui_prioritas(daftar_tugas)
            simpan_tugas(daftar_tugas)
            tampilkan_daftar_tugas(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "3":
            ubah_tugas(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "4":
            hapus_tugas(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "5":
            tandai_tugas_selesai(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "6":
            kelola_mata_kuliah(daftar_mata_kuliah)
        elif pilihan == "7":
            tampilkan_pengingat_tenggat(daftar_tugas, daftar_mata_kuliah)
        elif pilihan == "8":
            print("Terima kasih telah menggunakan MTK CLI.")
            break
        else:
            print("Pilihan tidak valid. Silakan pilih menu 1 sampai 8.")


if __name__ == "__main__":
    main()
