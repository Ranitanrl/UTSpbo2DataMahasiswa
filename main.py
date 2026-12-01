"""Entry point + dependency injection (Composition Root)."""
from app.data.api_repository import ApiMahasiswaRepository
from app.usecases.mahasiswa_usecases import MahasiswaUseCase
from app.presentation.gui import MahasiswaApp

API_URL = "http://localhost/api_mahasiswa/mahasiswa.php"

if __name__ == "__main__":
    repo = ApiMahasiswaRepository(API_URL)
    usecase = MahasiswaUseCase(repo)
    MahasiswaApp(usecase).mainloop()
