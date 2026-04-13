import tkinter as tk
from tkinter import messagebox

# DATA KERUSAKAN & GEJALA
# Struktur: "Nama Kerusakan": ["gejala1", "gejala2", ...]
database_kerusakan = {
    "RAM Rusak": ["blue_screen", "sering_restart", "gagal_booting", "bunyi_beep"],
    "Overheat (Prosesor)": ["mati_mendadak", "kipas_berisik", "lambat", "panas_berlebih"],
    "Hardisk Corrupt": ["gagal_booting", "file_hilang", "loading_lama", "bunyi_klik"],
    "VGA Bermasalah": ["layar_artefak", "blue_screen", "layar_hitam", "resolusi_berubah"],
    "Power Supply (PSU) Lemah": ["mati_mendadak", "gagal_booting", "sering_restart", "tidak_menyala"],
    "Motherboard Bermasalah": ["tidak_menyala", "bunyi_beep", "port_tidak_berfungsi", "gagal_booting"],
    "Infeksi Virus/Malware": ["lambat", "file_hilang", "iklan_muncul", "program_crash"]
}

# SOLUSI UNTUK SETIAP KERUSAKAN
solusi_kerusakan = {
    "RAM Rusak": "Lepas dan bersihkan pin RAM dengan penghapus karet. Coba pasang di slot berbeda.",
    "Overheat (Prosesor)": "Bersihkan debu pada heatsink dan kipas. Ganti thermal paste prosesor.",
    "Hardisk Corrupt": "Jalankan CHKDSK via Command Prompt. Backup data segera, pertimbangkan ganti SSD.",
    "VGA Bermasalah": "Update atau reinstall driver VGA. Bersihkan slot VGA card dan pasang kembali.",
    "Power Supply (PSU) Lemah": "Periksa kabel power dan konektor. Uji PSU dengan PSU tester, ganti jika perlu.",
    "Motherboard Bermasalah": "Periksa kapasitor menggembung. Reset BIOS dengan cabut baterai CMOS.",
    "Infeksi Virus/Malware": "Jalankan full scan antivirus. Gunakan Malwarebytes untuk deep scan."
}

# DAFTAR SEMUA GEJALA UNTUK PERTANYAAN
semua_gejala = [
    ("blue_screen",          "Apakah sering muncul Blue Screen of Death (BSOD)?"),
    ("sering_restart",       "Apakah komputer/laptop sering restart sendiri?"),
    ("gagal_booting",        "Apakah gagal masuk ke sistem operasi saat booting?"),
    ("bunyi_beep",           "Apakah ada bunyi beep saat komputer dinyalakan?"),
    ("mati_mendadak",        "Apakah komputer/laptop mati mendadak tanpa peringatan?"),
    ("kipas_berisik",        "Apakah kipas terdengar sangat berisik atau kencang?"),
    ("lambat",               "Apakah performa sangat lambat saat digunakan?"),
    ("panas_berlebih",       "Apakah badan laptop/PC terasa sangat panas?"),
    ("file_hilang",          "Apakah file tiba-tiba hilang atau tidak bisa dibuka?"),
    ("loading_lama",         "Apakah loading sistem atau aplikasi sangat lama?"),
    ("bunyi_klik",           "Apakah terdengar bunyi klik-klik dari dalam komputer?"),
    ("layar_artefak",        "Apakah muncul garis atau warna aneh di layar?"),
    ("layar_hitam",          "Apakah layar tiba-tiba menjadi hitam?"),
    ("resolusi_berubah",     "Apakah resolusi layar berubah sendiri?"),
    ("tidak_menyala",        "Apakah komputer/laptop sama sekali tidak menyala?"),
    ("port_tidak_berfungsi", "Apakah beberapa port USB atau HDMI tidak berfungsi?"),
    ("iklan_muncul",         "Apakah sering muncul iklan atau pop-up tiba-tiba?"),
    ("program_crash",        "Apakah aplikasi sering berhenti atau crash sendiri?")
]

class AplikasiPakar:
    def __init__(self, root):
        self.root = root
        self.root.title("Sistem Pakar Diagnosa Kerusakan Komputer")
        self.gejala_terpilih = []
        self.index_pertanyaan = 0

        # Label Pertanyaan
        self.label_tanya = tk.Label(root, text="Selamat Datang di Sistem Pakar\nDiagnosa Kerusakan Komputer", font=("Arial", 12), wraplength=350, justify="center")
        self.label_tanya.pack(pady=20)

        # Tombol Mulai
        self.btn_mulai = tk.Button(root, text="Mulai Diagnosa", command=self.mulai_tanya)
        self.btn_mulai.pack(pady=10)

        # Frame Tombol Jawaban (Disembunyikan di awal)
        self.frame_jawaban = tk.Frame(root)
        self.btn_ya = tk.Button(self.frame_jawaban, text="YA", width=10, command=lambda: self.jawab('y'))
        self.btn_tidak = tk.Button(self.frame_jawaban, text="TIDAK", width=10, command=lambda: self.jawab('t'))
        self.btn_ya.pack(side=tk.LEFT, padx=10)
        self.btn_tidak.pack(side=tk.LEFT, padx=10)

    def mulai_tanya(self):
        self.gejala_terpilih = []
        self.index_pertanyaan = 0
        self.btn_mulai.pack_forget()  # Sembunyikan tombol mulai
        self.frame_jawaban.pack(pady=20)
        self.tampilkan_pertanyaan()

    def tampilkan_pertanyaan(self):
        if self.index_pertanyaan < len(semua_gejala):
            kode, teks = semua_gejala[self.index_pertanyaan]
            self.label_tanya.config(text=teks)
        else:
            self.proses_hasil()

    def jawab(self, respon):
        if respon == 'y':
            kode = semua_gejala[self.index_pertanyaan][0]
            self.gejala_terpilih.append(kode)

        self.index_pertanyaan += 1
        self.tampilkan_pertanyaan()

    def proses_hasil(self):
        hasil = []
        for kerusakan, syarat in database_kerusakan.items():
            # Cek apakah gejala_terpilih mengandung semua syarat kerusakan
            if all(s in self.gejala_terpilih for s in syarat):
                hasil.append(kerusakan)

        if hasil:
            pesan = ""
            for kerusakan in hasil:
                pesan += f"Kerusakan : {kerusakan}\n"
                pesan += f"Solusi    : {solusi_kerusakan[kerusakan]}\n\n"
        else:
            pesan = "Tidak terdeteksi kerusakan yang spesifik.\nSaran: Bawa ke teknisi untuk pemeriksaan lebih lanjut."

        messagebox.showinfo("Hasil Diagnosa", f"Berdasarkan gejala Anda:\n\n{pesan}")

        # Reset ke awal
        self.frame_jawaban.pack_forget()
        self.btn_mulai.pack(pady=10)
        self.label_tanya.config(text="Diagnosa Selesai. Ingin mengulang?")

# Menjalankan Aplikasi
if __name__ == "__main__":
    root = tk.Tk()
    root.geometry("400x250")
    app = AplikasiPakar(root)
    root.mainloop()