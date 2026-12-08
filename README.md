- Nama: Ranita Nurul Fitri
- NIM: 25110016

Aplikasi Desktop Python GUI (Tkinter) CRUD Data Mahasiswa (NIM, Nama, Jurusan, IPK)
yang terhubung ke REST API PHP + MySQL (Laragon), dengan Clean Architecture.

## Screenshot
<img width="1920" height="1080" alt="Screenshot (127)" src="https://github.com/user-attachments/assets/3013458a-9536-4e20-a86c-0755652dba36" />


## Struktur Clean Architecture
```
app/domain        -> Entity Mahasiswa + interface Repository
app/usecases      -> Aturan bisnis & validasi
app/data          -> Implementasi repository (REST API via requests)
app/presentation  -> GUI Tkinter
main.py           -> Dependency Injection
```

## Cara Menjalankan
1. Start **Laragon** (Apache + MySQL).
2. Buka `http://localhost/phpmyadmin` -> tab **Import** -> pilih `database/db_mahasiswa.sql`.
3. Salin folder `api_mahasiswa` ke `C:\laragon\www\`.
   Tes di browser: `http://localhost/api_mahasiswa/mahasiswa.php`
4. `pip install -r requirements.txt`
5. `python main.py`

## Build .exe
`pyinstaller --onefile --noconsole --name DataMahasiswa main.py`
File hasil ada di folder `dist/`.

## Endpoint
| Method | URL | Fungsi |
|---|---|---|
| GET | /api_mahasiswa/mahasiswa.php | Read semua |
| POST | /api_mahasiswa/mahasiswa.php | Create |
| PUT | /api_mahasiswa/mahasiswa.php?id=1 | Update |
| DELETE | /api_mahasiswa/mahasiswa.php?id=1 | Delete |
