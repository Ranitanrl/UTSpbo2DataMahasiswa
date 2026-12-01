"""Layer Domain: entitas & kontrak (tidak bergantung pada layer lain)."""
from abc import ABC, abstractmethod
from dataclasses import dataclass
from typing import List, Optional


@dataclass
class Mahasiswa:
    nim: str
    nama: str
    jurusan: str
    angkatan: int
    ipk: float
    id: Optional[int] = None


class RepositoryError(Exception):
    """Error saat berkomunikasi dengan sumber data."""


class MahasiswaRepository(ABC):
    @abstractmethod
    def get_all(self) -> List[Mahasiswa]: ...

    @abstractmethod
    def create(self, mhs: Mahasiswa) -> None: ...

    @abstractmethod
    def update(self, mhs: Mahasiswa) -> None: ...

    @abstractmethod
    def delete(self, id: int) -> None: ...