"""Layer Use Case: aturan bisnis aplikasi."""
from typing import List
from app.domain.entities import Mahasiswa, MahasiswaRepository


class ValidationError(Exception):
    pass


def _validate(mhs: Mahasiswa) -> None:
    if not mhs.nim.strip() or not mhs.nama.strip() or not mhs.jurusan.strip():
        raise ValidationError("NIM, Nama, dan Jurusan tidak boleh kosong.")
    if not (1900 <= mhs.angkatan <= 2100) or len(str(mhs.angkatan)) != 4:
        raise ValidationError("Angkatan harus berupa 4 digit tahun, contoh 2024.")
    if not (0.0 <= mhs.ipk <= 4.0):
        raise ValidationError("IPK harus antara 0.00 dan 4.00.")


class MahasiswaUseCase:
    def __init__(self, repo: MahasiswaRepository):
        self.repo = repo

    def tampilkan_semua(self) -> List[Mahasiswa]:
        return self.repo.get_all()

    def tambah(self, mhs: Mahasiswa) -> None:
        _validate(mhs)
        self.repo.create(mhs)

    def ubah(self, mhs: Mahasiswa) -> None:
        if mhs.id is None:
            raise ValidationError("Pilih data yang akan diubah.")
        _validate(mhs)
        self.repo.update(mhs)

    def hapus(self, id: int) -> None:
        self.repo.delete(id)