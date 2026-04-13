# H1D024040-PraktikumKB-Pertemuan4

## Fitur
- Diagnosa 7 jenis kerusakan komputer/laptop
- Antarmuka GUI sederhana berbasis Tkinter
- Sistem pertanyaan Ya/Tidak untuk mendeteksi gejala
- Menampilkan hasil diagnosa beserta solusi singkat
- Bisa diulang tanpa menutup aplikasi

## Kerusakan, gejala dan solusi
1. RAM Rusak
Gejala: Blue Screen (BSOD), sering restart, gagal booting, bunyi beep.
Solusi: Bersihkan pin RAM pakai penghapus karet atau pindah slot.

2. Overheat (Prosesor)
Gejala: Laptop/PC mati mendadak, kipas berisik, performa lambat/lemot.
Solusi: Bersihkan debu di kipas dan ganti thermal paste prosesor.

3. Hardisk Corrupt
Gejala: Gagal booting, file hilang, loading lama, bunyi "klik-klik".
Solusi: Jalankan CHKDSK via CMD, segera backup data, atau ganti ke SSD.

4. VGA Bermasalah
Gejala: Garis/warna aneh di layar, layar hitam tiba-tiba, resolusi berubah.
Solusi: Update/reinstall driver atau bersihkan slot kartu VGA.

5. Power Supply (PSU) Lemah
Gejala: Komputer tidak menyala, sering restart sendiri, mati mendadak.
Solusi: Cek kabel/konektor, uji dengan PSU tester, atau ganti unit baru.

6. Motherboard Bermasalah
Gejala: Mati total, port USB/HDMI mati, kapasitor terlihat menggembung.
Solusi: Reset BIOS (cabut baterai CMOS) atau cek fisik komponen board.

7. Infeksi Virus/Malware
Gejala: Performa drop, banyak iklan/pop-up, aplikasi sering crash.
Solusi: Scan total pakai Antivirus atau Malwarebytes.

## Library yang Digunakan
### tkinter
Library bawaan Python yang digunakan untuk membangun antarmuka GUI, meliputi:
- Pembuatan window utama aplikasi (`Tk`)
- Komponen label untuk menampilkan pertanyaan (`Label`)
- Komponen tombol untuk interaksi pengguna (`Button`)
- Komponen frame sebagai wadah tombol jawaban (`Frame`)
- Menampilkan hasil diagnosa dalam bentuk popup (`messagebox`)
