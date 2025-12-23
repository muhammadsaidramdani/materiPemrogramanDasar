import tkinter as tk
from tkinter import messagebox, ttk


def simpan():
    messagebox.showinfo("Info", "Data berhasil disimpan!")


def ulangi():
    entry_nama.delete(0, tk.END)
    combo_jenis.set('')
    entry_jumlah.delete(0, tk.END)
    entry_satuan.delete(0, tk.END)
    kondisi_var.set("")


def keluar():
    root.destroy()


root = tk.Tk()
root.title("Input Inventaris Lab Komputer")
root.configure(bg='lightblue')
root.geometry('680x360')
root.resizable(False, False)

frame_judul = tk.Frame(root, bg='gray', padx=5, pady=5)
frame_judul.pack(fill='x')
label_judul = tk.Label(frame_judul, text="INPUT INVENTARIS LAB KOMPUTER", font=('Arial', 14), bg='gray')
label_judul.pack()


frame_isi = tk.Frame(root, bd=5, relief="solid", padx=20, pady=15, bg='white', width=150, height=150)
frame_isi.pack(pady=10)
frame_isi.pack_propagate(False)


tk.Label(frame_isi, text="Nama Barang", bg='white').grid(row=0, column=0, sticky="w", padx=5)
entry_nama = tk.Entry(frame_isi, bg='yellow', width=20)
entry_nama.grid(row=0, column=1, padx=5)

tk.Label(frame_isi, text="Jenis Barang", bg='white').grid(row=0, column=2, sticky="w", padx=5)
combo_jenis = ttk.Combobox(frame_isi, values=["Elektronik", "Non Elektronik","komputer","Mouse"], width=20, style="Yellow.TCombobox")
combo_jenis.grid(row=0, column=3, padx=5)


tk.Label(frame_isi, text="Banyak Barang", bg='white').grid(row=1, column=0, sticky="w", pady=10, padx=5)
entry_jumlah = tk.Entry(frame_isi, bg='yellow', width=10)
entry_jumlah.grid(row=1, column=1, sticky='w', padx=5)

tk.Label(frame_isi, text="satuan", bg='white').grid(row=1, column=2, sticky="w", padx=5)
entry_satuan = tk.Entry(frame_isi, bg='yellow', width=20)
entry_satuan.grid(row=1, column=3, sticky='w', padx=5)


tk.Label(frame_isi, text="Kondisi baru/bekas", bg='white').grid(row=2, column=0, sticky="nw", padx=5)
kondisi_var = tk.StringVar()
tk.Radiobutton(frame_isi, text="Baru", variable=kondisi_var, value="Baru", bg='white').grid(row=2, column=1, sticky="w", padx=5)
tk.Radiobutton(frame_isi, text="Bekas", variable=kondisi_var, value="Bekas", bg='white').grid(row=3, column=1, sticky="w", padx=5)


frame_tombol_wrapper = tk.Frame(root, bg='lightblue', pady=5)
frame_tombol_wrapper.pack()

frame_tombol = tk.Frame(frame_tombol_wrapper, bd=5, relief="solid", bg='gray', padx=10, pady=5)
frame_tombol.pack()

tk.Button(frame_tombol, text="Simpan", width=20, command=simpan).pack(side='left', padx=10)
tk.Button(frame_tombol, text="Ulangi", width=18, command=ulangi).pack(side='left', padx=10)
tk.Button(frame_tombol, text="Exit", width=20, command=keluar).pack(side='left', padx=10)


style = ttk.Style()
style.theme_use('default')
style.configure("Yellow.TCombobox", fieldbackground="yellow", background="yellow")

root.mainloop()