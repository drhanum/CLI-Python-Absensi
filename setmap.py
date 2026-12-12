# Penyimpanan data utama sistem: map dan set.
# - users_map : map ID/NIM -> data pengguna (dosen dan mahasiswa)
# - hadir_set : set pasangan (nim, kelas) yang statusnya Hadir
class DataStore:
    def __init__(self):
        self.users_map = {
            "D01": {
                "nama": "Dr. Simon Pranata Barus, S.Kom., M.Kom.",
                "role": "dosen",
                "kelas_diampu": {
                    "Struktur Data (IF-1A)",
                    "Basis Data (IF-1B)",
                    "Analisis Sistem (S1-1A)",
                },
            },
            "D02": {
                "nama": "Ary Budi Warso, S.Kom., M.Kom.",
                "role": "dosen",
                "kelas_diampu": {"Algoritma (SI-1B)"},
            },
            "M01": {
                "nama": "Dwi Riani Hanum",
                "role": "mahasiswa",
                "daftar_kelas": [
                    [
                        "Fakultas Ilmu Komputer",
                        "Informatika",
                        "Struktur Data (IF-1A)",
                    ],
                    [
                        "Fakultas Ilmu Komputer",
                        "Informatika",
                        "Basis Data (IF-1B)",
                    ],
                ],
            },
            "M02": {
                "nama": "Desta Althaaf",
                "role": "mahasiswa",
                "daftar_kelas": [
                    [
                        "Fakultas Ilmu Komputer",
                        "Informatika",
                        "Struktur Data (IF-1A)",
                    ],
                    [
                        "Fakultas Ilmu Komputer",
                        "Sistem Informasi",
                        "Analisis Sistem (S1-1A)",
                    ],
                ],
            },
            "M03": {
                "nama": "Yohanes Tombeng",
                "role": "mahasiswa",
                "daftar_kelas": [
                    [
                        "Fakultas Ilmu Komputer",
                        "Sistem Informasi",
                        "Algoritma (SI-1B)",
                    ],
                    [
                        "Fakultas Ilmu Komputer",
                        "Informatika",
                        "Basis Data (IF-1B)",
                    ],
                ],
            },
        }

        self.hadir_set = set()
