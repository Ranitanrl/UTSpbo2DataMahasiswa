"""Layer Data: implementasi repository memakai REST API (urllib bawaan Python)."""
import json
import urllib.request
import urllib.error
from typing import List
from app.domain.entities import Mahasiswa, MahasiswaRepository, RepositoryError


class ApiMahasiswaRepository(MahasiswaRepository):
    def __init__(self, base_url: str):
        self.base_url = base_url

    def _request(self, method: str, params: dict = None, payload: dict = None):
        url = self.base_url
        if params:
            url += "?" + "&".join(f"{k}={v}" for k, v in params.items())
        data = json.dumps(payload).encode("utf-8") if payload is not None else None
        req = urllib.request.Request(url, data=data, method=method,
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=10) as resp:
                body = json.loads(resp.read().decode("utf-8"))
        except urllib.error.HTTPError as e:
            try:
                body = json.loads(e.read().decode("utf-8"))
            except ValueError:
                raise RepositoryError(f"Server error ({e.code}).")
        except urllib.error.URLError:
            raise RepositoryError("Tidak dapat terhubung ke API. Pastikan Laragon (Apache & MySQL) sudah Start.")
        except ValueError:
            raise RepositoryError("Respons API tidak valid.")
        if not body.get("status"):
            raise RepositoryError(body.get("message", "Terjadi kesalahan"))
        return body.get("data")

    def get_all(self) -> List[Mahasiswa]:
        data = self._request("GET") or []
        return [Mahasiswa(id=int(d["id"]), nim=d["nim"], nama=d["nama"], jurusan=d["jurusan"],
                          angkatan=int(d["angkatan"]), ipk=float(d["ipk"])) for d in data]

    def create(self, mhs: Mahasiswa) -> None:
        self._request("POST", payload=self._payload(mhs))

    def update(self, mhs: Mahasiswa) -> None:
        self._request("PUT", params={"id": mhs.id}, payload=self._payload(mhs))

    def delete(self, id: int) -> None:
        self._request("DELETE", params={"id": id})

    @staticmethod
    def _payload(m: Mahasiswa) -> dict:
        return {"nim": m.nim, "nama": m.nama, "jurusan": m.jurusan, "angkatan": m.angkatan, "ipk": m.ipk}