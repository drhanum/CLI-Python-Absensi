# Linked list untuk menyimpan catatan absensi.
class LogNode:
    def __init__(self, log_id, nim, nama, kelas, status, waktu):
        self.log_id = log_id
        self.nim = nim
        self.nama = nama
        self.kelas = kelas
        self.status = status
        self.waktu = waktu
        self.next = None


class AttendanceLinkedList:
    TOTAL_SESI = 16

    def __init__(self):
        self.head = None
        self.counter_id = 1

    def tambah_log(self, nim, nama, kelas, status, waktu):
        node_baru = LogNode(
            self.counter_id, nim, nama, kelas, status, waktu
        )
        self.counter_id += 1

        if self.head is None:
            self.head = node_baru
            return node_baru

        node_sekarang = self.head
        while node_sekarang.next is not None:
            node_sekarang = node_sekarang.next

        node_sekarang.next = node_baru
        return node_baru

    def cari_log_by_id(self, log_id):
        node_sekarang = self.head

        while node_sekarang is not None:
            if node_sekarang.log_id == log_id:
                return node_sekarang
            node_sekarang = node_sekarang.next

        return None

    def tampilkan_per_dosen(self, kelas_diampu):
        node_sekarang = self.head
        ditemukan = False

        print("\n=== LOG ABSENSI KELAS YANG ANDA AMPU ===")
        print("ID   | Waktu    | NIM    | Nama            | Kelas                  | Status")
        print("-" * 75)

        while node_sekarang is not None:
            if node_sekarang.kelas in kelas_diampu:
                ditemukan = True
                print(
                    f"{node_sekarang.log_id:<4} | "
                    f"{node_sekarang.waktu:<8} | "
                    f"{node_sekarang.nim:<6} | "
                    f"{node_sekarang.nama:<15} | "
                    f"{node_sekarang.kelas:<22} | "
                    f"{node_sekarang.status}"
                )
            node_sekarang = node_sekarang.next

        if not ditemukan:
            print("Belum ada data absensi untuk kelas yang Anda ampu.")

        return ditemukan

    def tampilkan_per_nim(self, nim):
        node_sekarang = self.head
        ditemukan = False
        rekap_kelas = {}

        print(f"\n=== LAPORAN ABSENSI MAHASISWA (NIM: {nim}) ===")
        print("ID   | Waktu    | Kelas                    | Status")
        print("-" * 57)

        while node_sekarang is not None:
            if node_sekarang.nim == nim:
                ditemukan = True
                print(
                    f"{node_sekarang.log_id:<4} | "
                    f"{node_sekarang.waktu:<8} | "
                    f"{node_sekarang.kelas:<24} | "
                    f"{node_sekarang.status}"
                )

                if node_sekarang.kelas not in rekap_kelas:
                    rekap_kelas[node_sekarang.kelas] = {
                        "total": 0,
                        "hadir": 0,
                    }

                rekap_kelas[node_sekarang.kelas]["total"] += 1
                if node_sekarang.status.lower() == "hadir":
                    rekap_kelas[node_sekarang.kelas]["hadir"] += 1

            node_sekarang = node_sekarang.next

        if not ditemukan:
            print("Belum ada catatan absensi untuk NIM Anda.")
            return

        print("-" * 57)
        print("Ringkasan Persentase Kehadiran per Mata Kuliah:")

        for kelas in rekap_kelas:
            hadir = rekap_kelas[kelas]["hadir"]
            sesi_hadir = min(hadir, self.TOTAL_SESI)
            persentase = sesi_hadir / self.TOTAL_SESI * 100
            print(
                f"  {kelas:<24}: Hadir {sesi_hadir}/{self.TOTAL_SESI} sesi "
                f"({persentase:.1f}%)"
            )
