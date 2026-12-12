from datetime import datetime

from linklist import AttendanceLinkedList
from queue import ManualQueue
from setmap import DataStore
from tree import AcademicTree


class SistemAbsensiRoleBased:
    def __init__(self):
        self.data = DataStore()
        self.log_list = AttendanceLinkedList()
        self.academic_tree = AcademicTree("Fakultas Ilmu Komputer")

        self.setup_data_awal()

    def setup_data_awal(self):
        for user_id in self.data.users_map:
            data_user = self.data.users_map[user_id]

            if data_user["role"] == "mahasiswa":
                for jalur in data_user["daftar_kelas"]:
                    self.academic_tree.daftarkan_mahasiswa(user_id, jalur)

    def dosen_input_absen(self, user_id):
        kelas_diampu = self.data.users_map[user_id]["kelas_diampu"]
        self.academic_tree.tampilkan_rekap_bfs(
            self.data.hadir_set, kelas_diampu
        )

        input_kelas = input(
            "\nMasukkan nama atau kode kelas (contoh: IF-1A): "
        ).strip().lower()

        nama_kelas_valid = None
        for kelas in kelas_diampu:
            if input_kelas == kelas.lower():
                nama_kelas_valid = kelas
                break

            kode_kelas = kelas.lower().split("(")[-1].replace(")", "")
            if input_kelas == kode_kelas:
                nama_kelas_valid = kelas
                break

        if nama_kelas_valid is None:
            print(
                "Akses ditolak! Kelas tidak ditemukan atau "
                "Anda tidak mengampu kelas tersebut."
            )
            return

        node_kelas = self.academic_tree.cari_unit_bfs(nama_kelas_valid)
        if node_kelas is None or len(node_kelas.mahasiswa_nims) == 0:
            print("Data mahasiswa pada kelas ini kosong di dalam Tree!")
            return

        antrian_kelas = ManualQueue()
        daftar_nim = sorted(node_kelas.mahasiswa_nims)
        for nim in daftar_nim:
            antrian_kelas.enqueue(nim)

        waktu = datetime.now().strftime("%H:%M:%S")
        print(
            f"\nMemulai input absensi untuk {antrian_kelas.size} "
            f"mahasiswa di kelas {node_kelas.nama_unit}:"
        )

        while not antrian_kelas.is_empty():
            nim = antrian_kelas.dequeue()
            nama = self.data.users_map[nim]["nama"]
            prompt_status = (
                f"  -> {nim} - {nama} [Hadir/Izin/Sakit/Alpha]: "
            )
            while True:
                status_input = input(prompt_status).strip()
                if status_input == "":
                    status = "Alpha"
                    break

                status = status_input.capitalize()
                if status in ["Hadir", "Izin", "Sakit", "Alpha"]:
                    break

                print(
                    "Status tidak valid. Masukkan Hadir, Izin, Sakit, "
                    "Alpha, atau tekan Enter untuk Alpha."
                )

            self.log_list.tambah_log(
                nim, nama, node_kelas.nama_unit, status, waktu
            )

            if status == "Hadir":
                self.data.hadir_set.add((nim, node_kelas.nama_unit))
            else:
                self.data.hadir_set.discard((nim, node_kelas.nama_unit))

        print("Semua data absensi berhasil disimpan.")

    def dosen_edit_absen(self, user_id):
        kelas_diampu = self.data.users_map[user_id]["kelas_diampu"]
        ada_data = self.log_list.tampilkan_per_dosen(kelas_diampu)
        if not ada_data:
            return

        try:
            log_id = int(input("\nMasukkan ID Log yang ingin diedit: ").strip())
        except ValueError:
            print("ID harus berupa angka.")
            return

        node_log = self.log_list.cari_log_by_id(log_id)
        if node_log is None:
            print("Log ID tidak ditemukan di Linked List.")
            return

        if node_log.kelas not in kelas_diampu:
            print("Akses ditolak! Log tersebut bukan milik kelas Anda.")
            return

        print(
            f"Data saat ini: {node_log.nim} ({node_log.nama}) | "
            f"Kelas: {node_log.kelas} | Status: {node_log.status}"
        )
        status_baru = input(
            "Masukkan status baru [Hadir/Izin/Sakit/Alpha]: "
        ).strip().capitalize()

        if status_baru not in ["Hadir", "Izin", "Sakit", "Alpha"]:
            print("Status tidak valid.")
            return

        node_log.status = status_baru
        nim_dan_kelas = (node_log.nim, node_log.kelas)

        if status_baru == "Hadir":
            self.data.hadir_set.add(nim_dan_kelas)
        else:
            self.data.hadir_set.discard(nim_dan_kelas)

        print(f"Berhasil mengubah status ID #{log_id} menjadi {status_baru}.")

    def menu_dosen(self, user_id):
        info = self.data.users_map[user_id]
        daftar_ampu = sorted(info["kelas_diampu"])
        daftar_ampu_str = ", ".join(daftar_ampu)

        while True:
            print("\n" + "=" * 65)
            print(f" DASHBOARD DOSEN: {info['nama']} ({user_id})")
            print(f" Kelas Diampu   : {daftar_ampu_str}")
            print("=" * 65)
            print("1. Input Absensi Kelas")
            print("2. Edit Data Absensi Kelas Saya")
            print("3. Lihat Log Absensi Kelas Saya")
            print("4. Lihat Rekap Hierarki Mata Kuliah Saya")
            print("0. Logout")

            pilih = input("Pilih menu Dosen: ").strip()
            if pilih == "1":
                self.dosen_input_absen(user_id)
            elif pilih == "2":
                self.dosen_edit_absen(user_id)
            elif pilih == "3":
                self.log_list.tampilkan_per_dosen(info["kelas_diampu"])
            elif pilih == "4":
                self.academic_tree.tampilkan_rekap_bfs(
                    self.data.hadir_set, info["kelas_diampu"]
                )
            elif pilih == "0":
                break
            else:
                print("Pilihan tidak valid.")

    def menu_mahasiswa(self, nim):
        info = self.data.users_map[nim]
        daftar_kelas = []

        for jalur in info["daftar_kelas"]:
            daftar_kelas.append(jalur[-1])

        daftar_kelas_str = ", ".join(daftar_kelas)

        while True:
            print("\n" + "=" * 65)
            print(f" DASHBOARD MAHASISWA: {info['nama']} ({nim})")
            print(f" Kelas Terdaftar: {daftar_kelas_str}")
            print("=" * 65)
            print("1. Lihat Laporan & Persentase Absensi Saya")
            print("0. Logout")

            pilih = input("Pilih menu Mahasiswa: ").strip()
            if pilih == "1":
                self.log_list.tampilkan_per_nim(nim)
            elif pilih == "0":
                break
            else:
                print("Pilihan tidak valid.")

    def jalankan(self):
        while True:
            print("\n" + "*" * 60)
            print("   SISTEM ABSENSI KAMPUS   ")
            print("*" * 60)
            print("Akun Demo Tersedia:")
            print("  Dosen     : D01 (IF-1A & IF-1B), D02 (SI-1B)")
            print("  Mahasiswa : M01, M02, M03")
            print("  Ketik '0' untuk keluar program")

            user_id = input("\nMasukkan ID / NIM Anda: ").strip().upper()
            if user_id == "0":
                print("Program selesai.")
                break

            if user_id not in self.data.users_map:
                print("ID/NIM tidak ditemukan dalam database.")
                continue

            user = self.data.users_map[user_id]
            if user["role"] == "dosen":
                self.menu_dosen(user_id)
            elif user["role"] == "mahasiswa":
                self.menu_mahasiswa(user_id)


if __name__ == "__main__":
    app = SistemAbsensiRoleBased()
    app.jalankan()
