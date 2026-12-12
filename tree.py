from queue import ManualQueue
from stack import ManualStack


# Tree untuk menyimpan hubungan fakultas, prodi, dan kelas.
class TreeNode:
    def __init__(self, nama_unit):
        self.nama_unit = nama_unit
        self.children = {}
        self.mahasiswa_nims = set()

    def tambah_child(self, nama_sub_unit):
        if nama_sub_unit not in self.children:
            self.children[nama_sub_unit] = TreeNode(nama_sub_unit)
        return self.children[nama_sub_unit]


class AcademicTree:
    def __init__(self, nama_root):
        self.root = TreeNode(nama_root)

    def daftarkan_mahasiswa(self, nim, jalur):
        # jalur: [fakultas, prodi, kelas]; root sudah mewakili fakultas.
        node = self.root

        for unit in jalur[1:]:
            node = node.tambah_child(unit)

        node.mahasiswa_nims.add(nim)

    def cari_unit_bfs(self, nama_target):
        antrian = ManualQueue()
        antrian.enqueue(self.root)

        while not antrian.is_empty():
            node = antrian.dequeue()

            if node.nama_unit.lower() == nama_target.lower():
                return node

            for nama_anak in node.children:
                antrian.enqueue(node.children[nama_anak])

        return None

    def punya_kelas_diampu(self, node, filter_kelas):
        if filter_kelas is None:
            return True

        if len(node.children) == 0:
            return node.nama_unit in filter_kelas

        for nama_anak in node.children:
            anak = node.children[nama_anak]
            if self.punya_kelas_diampu(anak, filter_kelas):
                return True

        return False

    def tampilkan_cabang(self, node_awal, rekap, filter_kelas):
        # DFS iteratif: stack menggantikan rekursi.
        tumpukan = ManualStack()
        tumpukan.push((node_awal, 0))

        while not tumpukan.is_empty():
            node, level = tumpukan.pop()

            if not self.punya_kelas_diampu(node, filter_kelas):
                continue

            indentasi = "   " * level
            if level > 0:
                indentasi += "└── "

            print(indentasi + node.nama_unit + rekap[node.nama_unit])

            # Anak di-push terbalik supaya yang pertama ter-pop lebih dulu.
            daftar_anak = list(node.children.values())
            for anak in reversed(daftar_anak):
                tumpukan.push((anak, level + 1))

    def tampilkan_rekap_bfs(self, hadir_aktif, filter_kelas=None):
        print("\n=== REKAP HIERARKI MATA KULIAH DIAMPU ===")

        rekap = {}
        antrian = ManualQueue()
        antrian.enqueue(self.root)

        while not antrian.is_empty():
            node = antrian.dequeue()

            if len(node.mahasiswa_nims) > 0:
                jumlah_hadir = 0
                for nim in node.mahasiswa_nims:
                    if (nim, node.nama_unit) in hadir_aktif:
                        jumlah_hadir += 1

                rekap[node.nama_unit] = (
                    f" [Terdaftar: {len(node.mahasiswa_nims)} Mhs"
                    f" | Hadir Terakhir: {jumlah_hadir}]"
                )
            else:
                rekap[node.nama_unit] = ""

            for nama_anak in node.children:
                antrian.enqueue(node.children[nama_anak])

        self.tampilkan_cabang(self.root, rekap, filter_kelas)
