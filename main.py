import csv
import os
import tkinter as tk
from tkinter import messagebox, filedialog

import ttkbootstrap as ttk
from ttkbootstrap.constants import *


# =========================
# TIPE BENTUKAN DATA
# =========================
class Penghasilan:
    def __init__(self, nama, kategori, pendapatan, biaya):
        self.nama = nama
        self.kategori = kategori
        self.pendapatan = pendapatan
        self.biaya = biaya

    def laba(self):
        return self.pendapatan - self.biaya


# =========================
# APLIKASI GUI
# =========================
class AplikasiPenghasilan(ttk.Window):
    def __init__(self):
        super().__init__(title="Aplikasi Penghasilan Bulanan", themename="superhero")

        self.geometry("950x600")
        self.minsize(850, 520)

        # List utama penyimpanan data
        self.data_penghasilan = []

        # Variable form
        self.nama_var = tk.StringVar()
        self.kategori_var = tk.StringVar()
        self.pendapatan_var = tk.StringVar()
        self.biaya_var = tk.StringVar()
        self.keyword_var = tk.StringVar()
        self.bulan_var = tk.StringVar()

        self._buat_layout()
        self._refresh_tabel()

    # =========================
    # BAGIAN LAYOUT GUI
    # =========================
    def _buat_layout(self):
        container = ttk.Frame(self, padding=15)
        container.pack(fill=BOTH, expand=True)

        judul = ttk.Label(
            container,
            text="Manajemen Penghasilan Bulanan",
            font=("Segoe UI", 18, "bold"),
            bootstyle=PRIMARY
        )
        judul.pack(anchor=W, pady=(0, 15))

        main_frame = ttk.Frame(container)
        main_frame.pack(fill=BOTH, expand=True)

        # Panel kiri: form input dan tombol aksi
        form_frame = ttk.Labelframe(
            main_frame,
            text="Form Data",
            padding=15,
            bootstyle=PRIMARY
        )
        form_frame.pack(side=LEFT, fill=Y, padx=(0, 15))

        self._buat_form(form_frame)
        self._buat_tombol_aksi(form_frame)
        self._buat_ringkasan(form_frame)

        # Panel kanan: search dan tabel
        table_frame = ttk.Labelframe(
            main_frame,
            text="Tabel Data Penghasilan",
            padding=15,
            bootstyle=INFO
        )
        table_frame.pack(side=LEFT, fill=BOTH, expand=True)

        self._buat_search(table_frame)
        self._buat_tabel(table_frame)

    def _buat_form(self, parent):
        ttk.Label(parent, text="Nama").pack(anchor=W)
        ttk.Entry(parent, textvariable=self.nama_var, width=30).pack(fill=X, pady=(0, 8))

        ttk.Label(parent, text="Kategori").pack(anchor=W)
        ttk.Entry(parent, textvariable=self.kategori_var, width=30).pack(fill=X, pady=(0, 8))

        ttk.Label(parent, text="Pendapatan (Rp)").pack(anchor=W)
        ttk.Entry(parent, textvariable=self.pendapatan_var, width=30).pack(fill=X, pady=(0, 8))

        ttk.Label(parent, text="Biaya (Rp)").pack(anchor=W)
        ttk.Entry(parent, textvariable=self.biaya_var, width=30).pack(fill=X, pady=(0, 12))

    def _buat_tombol_aksi(self, parent):
        ttk.Button(
            parent,
            text="Tambah Data",
            command=self.tambah_data,
            bootstyle=SUCCESS
        ).pack(fill=X, pady=3)

        ttk.Button(
            parent,
            text="Edit Data Terpilih",
            command=self.edit_data,
            bootstyle=WARNING
        ).pack(fill=X, pady=3)

        ttk.Button(
            parent,
            text="Hapus Data Terpilih",
            command=self.hapus_data,
            bootstyle=DANGER
        ).pack(fill=X, pady=3)

        ttk.Button(
            parent,
            text="Urutkan Berdasarkan Laba",
            command=self.data_sorting,
            bootstyle=INFO
        ).pack(fill=X, pady=3)

        ttk.Button(
            parent,
            text="Kosongkan Form",
            command=self.kosongkan_form,
            bootstyle=SECONDARY
        ).pack(fill=X, pady=(3, 15))

        ttk.Separator(parent).pack(fill=X, pady=10)

        ttk.Label(parent, text="Bulan Laporan").pack(anchor=W)
        ttk.Entry(parent, textvariable=self.bulan_var, width=30).pack(fill=X, pady=(0, 8))

        ttk.Button(
            parent,
            text="Buat Laporan CSV",
            command=self.laporan_bulanan,
            bootstyle=PRIMARY
        ).pack(fill=X, pady=3)

    def _buat_ringkasan(self, parent):
        ttk.Separator(parent).pack(fill=X, pady=15)

        self.total_label = ttk.Label(
            parent,
            text="Total: Rp0 | Biaya: Rp0 | Laba: Rp0",
            wraplength=230,
            justify=LEFT,
            bootstyle=LIGHT
        )
        self.total_label.pack(anchor=W, pady=(0, 5))

        self.jumlah_label = ttk.Label(
            parent,
            text="Jumlah data: 0",
            bootstyle=SECONDARY
        )
        self.jumlah_label.pack(anchor=W)

    def _buat_search(self, parent):
        search_frame = ttk.Frame(parent)
        search_frame.pack(fill=X, pady=(0, 10))

        ttk.Entry(
            search_frame,
            textvariable=self.keyword_var
        ).pack(side=LEFT, fill=X, expand=True, padx=(0, 8))

        ttk.Button(
            search_frame,
            text="Cari",
            command=self.data_search,
            bootstyle=INFO
        ).pack(side=LEFT, padx=(0, 5))

        ttk.Button(
            search_frame,
            text="Reset",
            command=self._refresh_tabel,
            bootstyle=SECONDARY
        ).pack(side=LEFT)

    def _buat_tabel(self, parent):
        columns = ("index", "nama", "kategori", "pendapatan", "biaya", "laba")

        self.tabel = ttk.Treeview(
            parent,
            columns=columns,
            show="headings",
            bootstyle=INFO
        )

        self.tabel.heading("index", text="Index")
        self.tabel.heading("nama", text="Nama")
        self.tabel.heading("kategori", text="Kategori")
        self.tabel.heading("pendapatan", text="Pendapatan")
        self.tabel.heading("biaya", text="Biaya")
        self.tabel.heading("laba", text="Laba")

        self.tabel.column("index", width=60, anchor=CENTER)
        self.tabel.column("nama", width=160)
        self.tabel.column("kategori", width=140)
        self.tabel.column("pendapatan", width=120, anchor=E)
        self.tabel.column("biaya", width=120, anchor=E)
        self.tabel.column("laba", width=120, anchor=E)

        scrollbar_y = ttk.Scrollbar(parent, orient=VERTICAL, command=self.tabel.yview)
        self.tabel.configure(yscrollcommand=scrollbar_y.set)

        self.tabel.pack(side=LEFT, fill=BOTH, expand=True)
        scrollbar_y.pack(side=RIGHT, fill=Y)

        self.tabel.bind("<<TreeviewSelect>>", self.pilih_data)

    # =========================
    # HELPER
    # =========================
    def validasi_form(self):
        nama = self.nama_var.get().strip()
        kategori = self.kategori_var.get().strip()
        pendapatan_text = self.pendapatan_var.get().strip()
        biaya_text = self.biaya_var.get().strip()

        if not nama or not kategori or not pendapatan_text or not biaya_text:
            messagebox.showwarning("Validasi Gagal", "Semua field wajib diisi.")
            return None

        if not pendapatan_text.isdigit() or not biaya_text.isdigit():
            messagebox.showwarning(
                "Validasi Gagal",
                "Pendapatan dan biaya harus berupa angka bulat positif."
            )
            return None

        pendapatan = int(pendapatan_text)
        biaya = int(biaya_text)

        return nama, kategori, pendapatan, biaya

    def format_rupiah(self, nilai):
        return f"Rp{nilai:,.0f}".replace(",", ".")

    def get_index_terpilih(self, tampilkan_warning=True):
        selected_item = self.tabel.selection()

        if not selected_item:
            if tampilkan_warning:
                messagebox.showwarning("Data Belum Dipilih", "Pilih satu data dari tabel terlebih dahulu.")
            return None

        nilai_item = self.tabel.item(selected_item[0], "values")
        return int(nilai_item[0])

    def kosongkan_form(self):
        self.nama_var.set("")
        self.kategori_var.set("")
        self.pendapatan_var.set("")
        self.biaya_var.set("")
        self.tabel.selection_remove(self.tabel.selection())

    def _refresh_ringkasan(self):
        total_pendapatan, total_biaya, laba = self.hitung_total_laba()

        self.total_label.config(
            text=(
                f"Total: {self.format_rupiah(total_pendapatan)}\n"
                f"Biaya: {self.format_rupiah(total_biaya)}\n"
                f"Laba: {self.format_rupiah(laba)}"
            )
        )

        self.jumlah_label.config(text=f"Jumlah data: {len(self.data_penghasilan)}")

    def _refresh_tabel(self, data_tampil=None):
        self.tabel.delete(*self.tabel.get_children())

        if data_tampil is None:
            data_tampil = list(enumerate(self.data_penghasilan))

        for idx, data in data_tampil:
            self.tabel.insert(
                "",
                END,
                values=(
                    idx,
                    data.nama,
                    data.kategori,
                    self.format_rupiah(data.pendapatan),
                    self.format_rupiah(data.biaya),
                    self.format_rupiah(data.laba())
                )
            )

        self._refresh_ringkasan()

    # =========================
    # FUNGSI UTAMA PROGRAM
    # =========================
    def tambah_data(self):
        hasil_validasi = self.validasi_form()

        if hasil_validasi is None:
            return

        nama, kategori, pendapatan, biaya = hasil_validasi
        data = Penghasilan(nama, kategori, pendapatan, biaya)

        self.data_penghasilan.append(data)
        self._refresh_tabel()
        self.kosongkan_form()

        messagebox.showinfo("Berhasil", "Data berhasil ditambahkan.")

    def edit_data(self):
        idx = self.get_index_terpilih()

        if idx is None:
            return

        hasil_validasi = self.validasi_form()

        if hasil_validasi is None:
            return

        nama, kategori, pendapatan, biaya = hasil_validasi

        self.data_penghasilan[idx].nama = nama
        self.data_penghasilan[idx].kategori = kategori
        self.data_penghasilan[idx].pendapatan = pendapatan
        self.data_penghasilan[idx].biaya = biaya

        self._refresh_tabel()
        self.kosongkan_form()

        messagebox.showinfo("Berhasil", "Data berhasil diedit.")

    def hapus_data(self):
        idx = self.get_index_terpilih()

        if idx is None:
            return

        data = self.data_penghasilan[idx]

        konfirmasi = messagebox.askyesno(
            "Konfirmasi Hapus",
            (
                f"Yakin ingin menghapus data ini?\n\n"
                f"Nama: {data.nama}\n"
                f"Kategori: {data.kategori}\n"
                f"Pendapatan: {self.format_rupiah(data.pendapatan)}\n"
                f"Biaya: {self.format_rupiah(data.biaya)}"
            )
        )

        if not konfirmasi:
            return

        data_dihapus = self.data_penghasilan.pop(idx)
        self._refresh_tabel()
        self.kosongkan_form()

        messagebox.showinfo(
            "Berhasil",
            f"Data {data_dihapus.nama} pada index {idx} berhasil dihapus."
        )

    def hitung_total_laba(self):
        total_pendapatan = 0
        total_biaya = 0

        for data in self.data_penghasilan:
            total_pendapatan += data.pendapatan
            total_biaya += data.biaya

        laba = total_pendapatan - total_biaya
        return total_pendapatan, total_biaya, laba

    def data_search(self):
        keyword = self.keyword_var.get().strip().lower()

        if keyword == "":
            messagebox.showwarning("Keyword Kosong", "Keyword pencarian tidak boleh kosong.")
            return

        hasil = []

        for idx, data in enumerate(self.data_penghasilan):
            if keyword in data.nama.lower() or keyword in data.kategori.lower():
                hasil.append((idx, data))

        self._refresh_tabel(hasil)

        if hasil:
            messagebox.showinfo("Hasil Pencarian", f"{len(hasil)} data ditemukan.")
        else:
            messagebox.showinfo("Hasil Pencarian", "Data tidak ditemukan.")

    def data_sorting(self):
        if len(self.data_penghasilan) == 0:
            messagebox.showwarning("Data Kosong", "Tidak ada data yang bisa diurutkan.")
            return

        # Insertion sort berdasarkan laba terbesar
        for i in range(1, len(self.data_penghasilan)):
            key = self.data_penghasilan[i]
            j = i - 1

            while j >= 0 and key.laba() > self.data_penghasilan[j].laba():
                self.data_penghasilan[j + 1] = self.data_penghasilan[j]
                j -= 1

            self.data_penghasilan[j + 1] = key

        self._refresh_tabel()
        messagebox.showinfo("Berhasil", "Data berhasil diurutkan berdasarkan laba terbesar.")

    def pilih_data(self, event=None):
        # Event TreeviewSelect juga terpanggil saat tabel di-refresh/selection dihapus.
        # Pada kondisi itu tidak perlu menampilkan messagebox warning.
        idx = self.get_index_terpilih(tampilkan_warning=False)

        if idx is None:
            return

        data = self.data_penghasilan[idx]

        self.nama_var.set(data.nama)
        self.kategori_var.set(data.kategori)
        self.pendapatan_var.set(str(data.pendapatan))
        self.biaya_var.set(str(data.biaya))

    def laporan_bulanan(self):
        if len(self.data_penghasilan) == 0:
            messagebox.showwarning("Data Kosong", "Tidak ada data untuk dibuat laporan.")
            return

        bulan = self.bulan_var.get().strip()

        if bulan == "":
            messagebox.showwarning("Bulan Kosong", "Masukkan bulan laporan terlebih dahulu.")
            return

        default_filename = f"laporan_{bulan}.csv"

        filepath = filedialog.asksaveasfilename(
            title="Simpan Laporan CSV",
            initialfile=default_filename,
            defaultextension=".csv",
            filetypes=[("CSV Files", "*.csv")]
        )

        if not filepath:
            return

        with open(filepath, mode="w", newline="", encoding="utf-8") as file:
            writer = csv.writer(file)

            writer.writerow(["Nama", "Kategori", "Pendapatan", "Biaya", "Laba"])

            for data in self.data_penghasilan:
                writer.writerow([
                    data.nama,
                    data.kategori,
                    data.pendapatan,
                    data.biaya,
                    data.laba()
                ])

            total_pendapatan, total_biaya, laba_total = self.hitung_total_laba()

            writer.writerow([])
            writer.writerow(["TOTAL", "", total_pendapatan, total_biaya, laba_total])

        messagebox.showinfo(
            "Berhasil",
            f"Laporan berhasil dibuat:\n{os.path.basename(filepath)}"
        )


if __name__ == "__main__":
    app = AplikasiPenghasilan()
    app.mainloop()
