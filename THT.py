import tkinter as tk
from tkinter import messagebox, ttk

data_gejala = {
    "G1": "Nafas abnormal",
    "G2": "Suara serak",
    "G3": "Perubahan kulit",
    "G4": "Telinga penuh",
    "G5": "Nyeri bicara menelan",
    "G6": "Nyeri tenggorokan",
    "G7": "Nyeri leher",
    "G8": "Pendarahan hidung",
    "G9": "Telinga berdenging",
    "G10": "Airliur menetes",
    "G11": "Perubahan suara",
    "G12": "Sakit kepala",
    "G13": "Nyeri pinggir hidung",
    "G14": "Serangan vertigo",
    "G15": "Getah bening",
    "G16": "Leher bengkak",
    "G17": "Hidung tersumbat",
    "G18": "Infeksi sinus",
    "G19": "Beratbadan turun",
    "G20": "Nyeri telinga",
    "G21": "Selaput lendir merah",
    "G22": "Benjolan leher",
    "G23": "Tubuh tak seimbang",
    "G24": "Bolamata bergerak",
    "G25": "Nyeri wajah",
    "G26": "Dahi sakit",
    "G27": "Batuk",
    "G28": "Tumbuh dimulut",
    "G29": "Benjolan dileher",
    "G30": "Nyeri antara mata",
    "G31": "Radang gendang telinga",
    "G32": "Tenggorokan gatal",
    "G33": "Hidung meler",
    "G34": "Tuli",
    "G35": "Mual muntah",
    "G36": "Letih lesu",
    "G37": "Demam"
}

data_penyakit = {
    "Tonsilitis": ["G37", "G12", "G5", "G27", "G6", "G21"],
    "Sinusitis Maksilaris": ["G37", "G12", "G27", "G17", "G33", "G36", "G29"],
    "Sinusitis Frontalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G26"],
    "Sinusitis Edmoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G21", "G30", "G13", "G26"],
    "Sinusitis Sfenoidalis": ["G37", "G12", "G27", "G17", "G33", "G36", "G29", "G7"],
    "Abses Peritonsiler": ["G37", "G12", "G6", "G15", "G2", "G29", "G10"],
    "Faringitis": ["G37", "G5", "G6", "G7", "G15"],
    "Kanker Laring": ["G5", "G27", "G6", "G15", "G2", "G19", "G1"],
    "Deviasi Septum": ["G37", "G17", "G20", "G8", "G18", "G25"],
    "Laringitis": ["G37", "G5", "G15", "G16", "G32"],
    "Kanker Leher & Kepala": ["G5", "G22", "G8", "G28", "G3", "G11"],
    "Otitis Media Akut": ["G37", "G20", "G35", "G31"],
    "Contact Ulcers": ["G5", "G2"],
    "Abses Parafaringeal": ["G5", "G16"],
    "Barotitis Media": ["G12", "G20"],
    "Kanker Nafasoring": ["G17", "G8"],
    "Kanker Tonsil": ["G6", "G29"],
    "Neuronitis Vestibularis": ["G35", "G24"],
    "Meniere": ["G20", "G35", "G14", "G4"],
    "Tumor Syaraf Pendengaran": ["G12", "G34", "G23"],
    "Kanker Leher Metastatik": ["G29"],
    "Osteosklerosis": ["G34", "G9"],
    "Vertigo Postular": ["G24"]
}

def diagnosa():
    gejala_dialami = [kode for kode, var in var_gejala.items() if var.get() == 1]
    
    if not gejala_dialami:
        messagebox.showwarning("Peringatan", "Harap pilih minimal satu gejala terlebih dahulu!")
        return

    hasil_diagnosa = []
    
    for penyakit, gejala_penyakit in data_penyakit.items():
        cocok = set(gejala_dialami).intersection(set(gejala_penyakit))
        persentase = (len(cocok) / len(gejala_penyakit)) * 100
        
        if persentase > 0:
            hasil_diagnosa.append((penyakit, persentase))
    
    hasil_diagnosa.sort(key=lambda x: x[1], reverse=True)
    
    if hasil_diagnosa:
        pesan = "=== HASIL DIAGNOSA ===\n\n"
        for i, (penyakit, persen) in enumerate(hasil_diagnosa[:3]):
            pesan += f"{i+1}. {penyakit} ({persen:.2f}% kecocokan)\n"
        
        if hasil_diagnosa[0][1] == 100.0:
            pesan += "\nKeterangan: Gejala Anda sangat cocok dengan penyakit utama di atas."
        else:
            pesan += "\nKeterangan: Hasil ini adalah kemungkinan terdekat. Silakan periksa ke dokter spesialis THT untuk diagnosa pasti."
            
        messagebox.showinfo("Hasil Diagnosa", pesan)
    else:
        messagebox.showinfo("Hasil Diagnosa", "Penyakit tidak ditemukan dalam basis pengetahuan kami berdasarkan gejala tersebut.")

def mulai_diagnosa():
    frame_awal.pack_forget()
    frame_diagnosa.pack(fill="both", expand=True, padx=20, pady=20)

def kembali_ke_awal():
    for var in var_gejala.values():
        var.set(0)
    frame_diagnosa.pack_forget()
    frame_awal.pack(fill="both", expand=True)

def keluar_aplikasi():
    root.destroy()

root = tk.Tk()
root.title("Sistem Pakar Diagnosa Penyakit THT")
root.geometry("500x600")

frame_awal = tk.Frame(root)

lbl_welcome = tk.Label(frame_awal, text="Sistem Pakar Diagnosa THT", font=("Arial", 18, "bold"))
lbl_welcome.pack(pady=(180, 20))

lbl_tanya = tk.Label(frame_awal, text="Mulai diagnosa?", font=("Arial", 14))
lbl_tanya.pack(pady=10)

frame_tombol_awal = tk.Frame(frame_awal)
frame_tombol_awal.pack(pady=20)

btn_ya = tk.Button(frame_tombol_awal, text="Ya", width=10, bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), command=mulai_diagnosa)
btn_ya.pack(side="left", padx=10)

btn_tidak = tk.Button(frame_tombol_awal, text="Tidak", width=10, bg="#f44336", fg="white", font=("Arial", 12, "bold"), command=keluar_aplikasi)
btn_tidak.pack(side="right", padx=10)

frame_awal.pack(fill="both", expand=True)

frame_diagnosa = tk.Frame(root)

lbl_judul = tk.Label(frame_diagnosa, text="Sistem Pakar Diagnosa THT", font=("Arial", 16, "bold"))
lbl_judul.pack(pady=(0, 10))

lbl_sub = tk.Label(frame_diagnosa, text="Pilih gejala yang Anda alami:", font=("Arial", 10))
lbl_sub.pack(anchor="w")

frame_container = tk.Frame(frame_diagnosa)
frame_container.pack(fill="both", expand=True, pady=10)

canvas = tk.Canvas(frame_container, highlightthickness=0)
scrollbar = ttk.Scrollbar(frame_container, orient="vertical", command=canvas.yview)
scrollable_frame = tk.Frame(canvas)

scrollable_frame.bind(
    "<Configure>",
    lambda e: canvas.configure(
        scrollregion=canvas.bbox("all")
    )
)

canvas.create_window((0, 0), window=scrollable_frame, anchor="nw")
canvas.configure(yscrollcommand=scrollbar.set)

canvas.pack(side="left", fill="both", expand=True)
scrollbar.pack(side="right", fill="y")

def _on_mousewheel(event):
    if event.delta:
        canvas.yview_scroll(int(-1 * (event.delta / 120)), "units")
    elif event.num == 4:
        canvas.yview_scroll(-1, "units")
    elif event.num == 5:
        canvas.yview_scroll(1, "units")

root.bind_all("<MouseWheel>", _on_mousewheel) 
root.bind_all("<Button-4>", _on_mousewheel)   
root.bind_all("<Button-5>", _on_mousewheel)   

var_gejala = {}
for kode, gejala in data_gejala.items():
    var = tk.IntVar()
    chk = tk.Checkbutton(scrollable_frame, text=f"[{kode}] {gejala}", variable=var, font=("Arial", 10))
    chk.pack(anchor="w", padx=5, pady=2)
    var_gejala[kode] = var

frame_aksi = tk.Frame(frame_diagnosa)
frame_aksi.pack(fill="x", pady=(10, 0))

btn_diagnosa = tk.Button(frame_aksi, text="Diagnosa Sekarang", bg="#4CAF50", fg="white", font=("Arial", 12, "bold"), command=diagnosa)
btn_diagnosa.pack(fill="x", pady=(0, 5))

btn_kembali = tk.Button(frame_aksi, text="Kembali ke Halaman Awal", bg="#2196F3", fg="white", font=("Arial", 10, "bold"), command=kembali_ke_awal)
btn_kembali.pack(fill="x")

root.mainloop()