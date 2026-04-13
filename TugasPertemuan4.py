import tkinter as tk
from tkinter import messagebox

# ==========================================
# 1. DATABASE GEJALA
# ==========================================
daftar_gejala = {
    "G01": "Terdengar bunyi beep berulang saat komputer dinyalakan",
    "G02": "Layar tidak menampilkan apa-apa (Blank Hitam)",
    "G03": "Sering terjadi Blue Screen (BSOD)",
    "G04": "Muncul garis-garis atau artefak aneh di layar",
    "G05": "Game atau aplikasi berat sering crash / force close tiba-tiba",
    "G06": "Komputer/Laptop mati mendadak saat digunakan",
    "G07": "Kipas berputar sangat kencang dan berisik (Over-fan)",
    "G08": "Performa tiba-tiba drop atau menjadi sangat lambat",
    "G09": "Proses booting (masuk OS Windows/Linux) memakan waktu sangat lama",
    "G10": "Aplikasi sering hang atau 'Not Responding'",
    "G11": "Komputer sering restart sendiri tanpa sebab yang jelas",
    "G12": "Tercium bau gosong dari dalam casing"
}

# ==========================================
# 2. KNOWLEDGE BASE & SOLUSI
# ==========================================
rules_kerusakan = {
    "RAM Rusak": {
        "gejala": {"G01", "G02", "G03"},
        "solusi": "Coba cabut dan bersihkan pin emas RAM menggunakan penghapus pensil, lalu pasang kembali dengan rapat. Jika masih gagal, tes dengan RAM lain."
    },
    "VGA / Kartu Grafis Bermasalah": {
        "gejala": {"G02", "G04", "G05"},
        "solusi": "Periksa kabel display (HDMI/VGA/DP). Coba update driver grafis. Jika artefak muncul sejak logo booting, kemungkinan chip VGA rusak secara fisik."
    },
    "Overheat (Prosesor Terlalu Panas)": {
        "gejala": {"G06", "G07", "G08"},
        "solusi": "Bongkar dan bersihkan gumpalan debu pada ventilasi dan heatsink. Segera ganti thermal paste pada prosesor yang mungkin sudah kering."
    },
    "Hardisk / SSD Corrupt": {
        "gejala": {"G03", "G09", "G10"},
        "solusi": "Segera backup data penting kamu! Jalankan perintah CHKDSK untuk memperbaiki sector error, atau cek kesehatan disk. Pertimbangkan ganti ke SSD baru."
    },
    "Power Supply (PSU) Lemah / Rusak": {
        "gejala": {"G06", "G11", "G12"},
        "solusi": "Segera matikan PC dan cabut dari listrik. Jangan dipaksakan menyala. Ganti dengan PSU baru yang memiliki kapasitas daya (Watt) memadai."
    }
}

# ==========================================
# 3. MESIN INFERENSI (LOGIKA DIAGNOSA)
# ==========================================
def jalankan_diagnosa(gejala_input):
    hasil_diagnosa = []
    
    # Looping ke dalam knowledge base
    for kerusakan, data in rules_kerusakan.items():
        gejala_syarat = data["gejala"]
        
        # Cek apakah syarat gejala penyakit ini merupakan bagian (subset) 
        # dari gejala yang dicentang oleh user
        if gejala_syarat.issubset(gejala_input):
            hasil_diagnosa.append({
                "kerusakan": kerusakan,
                "solusi": data["solusi"]
            })
            
    return hasil_diagnosa

# ==========================================
# 4. ANTARMUKA (GUI) DENGAN TKINTER
# ==========================================
class SistemPakarApp:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan PC/Laptop")
        self.root.geometry("600x550")
        self.root.configure(padx=20, pady=20)
        
        # Judul
        tk.Label(root, text="Diagnosa Kerusakan Hardware", font=("Arial", 16, "bold")).pack(pady=(0, 5))
        tk.Label(root, text="Centang gejala-gejala yang sedang dialami komputer Anda:", font=("Arial", 10)).pack(anchor="w", pady=(0, 15))

        # Frame untuk menampung Checkbox
        frame_gejala = tk.Frame(root)
        frame_gejala.pack(fill="both", expand=True)

        # Dictionary untuk menyimpan state Checkbox (True/False)
        self.gejala_vars = {}
        
        # Membuat Checkbox otomatis berdasarkan daftar_gejala
        for kode, deskripsi in daftar_gejala.items():
            var = tk.BooleanVar()
            chk = tk.Checkbutton(frame_gejala, text=deskripsi, variable=var, font=("Arial", 9), wraplength=550, justify="left")
            chk.pack(anchor="w", pady=2)
            self.gejala_vars[kode] = var

        # Tombol Diagnosa
        btn_diagnosa = tk.Button(root, text="Mulai Diagnosa", bg="#0078D7", fg="white", font=("Arial", 12, "bold"), command=self.proses_diagnosa)
        btn_diagnosa.pack(pady=20, fill="x")

    def proses_diagnosa(self):
        # 1. Kumpulkan semua kode gejala yang dicentang user
        gejala_terpilih = set()
        for kode, var in self.gejala_vars.items():
            if var.get() == True:
                gejala_terpilih.add(kode)
        
        # 2. Validasi input kosong
        if not gejala_terpilih:
            messagebox.showwarning("Peringatan", "Silakan centang minimal satu gejala terlebih dahulu!")
            return

        # 3. Panggil Mesin Inferensi
        hasil = jalankan_diagnosa(gejala_terpilih)

        # 4. Tampilkan Output
        if hasil:
            pesan = "=== HASIL DIAGNOSA ===\n\n"
            for item in hasil:
                pesan += f"Kerusakan: {item['kerusakan']}\n"
                pesan += f"Solusi: {item['solusi']}\n\n"
            
            messagebox.showinfo("Hasil Diagnosa", pesan)
        else:
            pesan_gagal = (
                "Gejala yang Anda masukkan tidak mengarah pada kerusakan spesifik di database kami.\n\n"
                "Solusi Umum:\n"
                "- Pastikan semua kabel terpasang dengan baik.\n"
                "- Coba lakukan restart ulang sistem.\n"
                "- Bawa ke teknisi jika masalah berlanjut."
            )
            messagebox.showinfo("Tidak Terdeteksi", pesan_gagal)

# Eksekusi Program
if __name__ == "__main__":
    root = tk.Tk()
    app = SistemPakarApp(root)
    root.mainloop()