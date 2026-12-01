"""Layer Presentation: GUI Tkinter."""
import tkinter as tk
from tkinter import ttk, messagebox
from app.domain.entities import Mahasiswa, RepositoryError
from app.usecases.mahasiswa_usecases import MahasiswaUseCase, ValidationError


class MahasiswaApp(tk.Tk):
    def __init__(self, usecase: MahasiswaUseCase):
        super().__init__()
        self.uc = usecase
        self.selected_id = None
        self.title("CRUD Data Mahasiswa - REST API")
        self.geometry("760x520")
        self.minsize(700, 480)
        self._build()
        self.muat_data()

    def _build(self):
        form = ttk.LabelFrame(self, text="Form Data Mahasiswa", padding=10)
        form.pack(fill="x", padx=12, pady=(12, 6))
        self.var = {k: tk.StringVar() for k in ("nim", "nama", "jurusan", "ipk")}
        for i, (k, label) in enumerate([("nim", "NIM"), ("nama", "Nama"), ("jurusan", "Jurusan"), ("ipk", "IPK")]):
            ttk.Label(form, text=label).grid(row=i, column=0, sticky="w", pady=3)
            ttk.Entry(form, textvariable=self.var[k], width=45).grid(row=i, column=1, sticky="ew", padx=8, pady=3)
        form.columnconfigure(1, weight=1)

        btns = ttk.Frame(self)
        btns.pack(fill="x", padx=12, pady=6)
        for text, cmd in [("Tambah", self.tambah), ("Ubah", self.ubah), ("Hapus", self.hapus),
                          ("Bersihkan", self.bersihkan), ("Refresh", self.muat_data)]:
            ttk.Button(btns, text=text, command=cmd).pack(side="left", padx=4)

        cols = ("nim", "nama", "jurusan", "ipk")
        self.tree = ttk.Treeview(self, columns=cols, show="headings", selectmode="browse")
        for c, w in zip(cols, (110, 250, 220, 70)):
            self.tree.heading(c, text=c.upper() if c in ("nim", "ipk") else c.capitalize())
            self.tree.column(c, width=w)
        sb = ttk.Scrollbar(self, orient="vertical", command=self.tree.yview)
        self.tree.configure(yscrollcommand=sb.set)
        self.tree.pack(side="left", fill="both", expand=True, padx=(12, 0), pady=(0, 12))
        sb.pack(side="left", fill="y", pady=(0, 12), padx=(0, 12))
        self.tree.bind("<<TreeviewSelect>>", self.pilih)

    # ---------- helper ----------
    def _ambil_form(self) -> Mahasiswa:
        try:
            ipk = float(self.var["ipk"].get().replace(",", ".")) if self.var["ipk"].get().strip() else -1
        except ValueError:
            raise ValidationError("IPK harus berupa angka.")
        return Mahasiswa(id=self.selected_id, nim=self.var["nim"].get(), nama=self.var["nama"].get(),
                         jurusan=self.var["jurusan"].get(), ipk=ipk)

    def _jalankan(self, fn, sukses=None):
        try:
            fn()
            if sukses:
                messagebox.showinfo("Sukses", sukses)
            self.bersihkan()
            self.muat_data()
        except (ValidationError, RepositoryError) as e:
            messagebox.showwarning("Peringatan", str(e))

    # ---------- aksi ----------
    def muat_data(self):
        try:
            data = self.uc.tampilkan_semua()
        except RepositoryError as e:
            messagebox.showerror("Error", str(e))
            return
        self.tree.delete(*self.tree.get_children())
        for m in data:
            self.tree.insert("", "end", iid=str(m.id), values=(m.nim, m.nama, m.jurusan, f"{m.ipk:.2f}"))

    def tambah(self):
        self._jalankan(lambda: self.uc.tambah(self._ambil_form()), "Data berhasil ditambahkan.")

    def ubah(self):
        if self.selected_id is None:
            messagebox.showwarning("Peringatan", "Pilih data pada tabel terlebih dahulu.")
            return
        self._jalankan(lambda: self.uc.ubah(self._ambil_form()), "Data berhasil diubah.")

    def hapus(self):
        if self.selected_id is None:
            messagebox.showwarning("Peringatan", "Pilih data pada tabel terlebih dahulu.")
            return
        if messagebox.askyesno("Konfirmasi", "Yakin ingin menghapus data ini?"):
            self._jalankan(lambda: self.uc.hapus(self.selected_id), "Data berhasil dihapus.")

    def pilih(self, _):
        sel = self.tree.selection()
        if not sel:
            return
        self.selected_id = int(sel[0])
        nim, nama, jurusan, ipk = self.tree.item(sel[0], "values")
        for k, v in zip(("nim", "nama", "jurusan", "ipk"), (nim, nama, jurusan, ipk)):
            self.var[k].set(v)

    def bersihkan(self):
        self.selected_id = None
        for v in self.var.values():
            v.set("")
        self.tree.selection_remove(self.tree.selection())
