import tkinter as tk
from tkinter import ttk
from datetime import datetime
from km_monitor import km_get_usage

class KMMonitor:
    def __init__(self, root):
        root.title("PC Monitor")
        root.geometry("400x350")
        root.resizable(False, False)

        cim = tk.Label(root, text="PC Monitor", font=("Arial", 20, "bold"))
        cim.pack(pady=15)

        self.cpu = tk.Label(root, text="CPU")
        self.cpu.pack()
        self.cpu_bar = ttk.Progressbar(root, length=300)
        self.cpu_bar.pack(pady=5)

        self.ram = tk.Label(root, text="RAM")
        self.ram.pack()
        self.ram_bar = ttk.Progressbar(root, length=300)
        self.ram_bar.pack(pady=5)

        self.disk = tk.Label(root, text="Lemez")
        self.disk.pack()
        self.disk_bar = ttk.Progressbar(root, length=300)
        self.disk_bar.pack(pady=5)

        gomb = tk.Button(root, text="Frissítés", command=self.km_refresh, width=15)
        gomb.pack(pady=15)

        self.ido = tk.Label(root, text="")
        self.ido.pack()

        self.km_refresh()

    def km_refresh(self):
        cpu, ram, disk = km_get_usage()

        self.cpu.config(text="CPU: " + str(cpu) + " %")
        self.cpu_bar["value"] = cpu

        self.ram.config(text="RAM: " + str(ram) + " %")
        self.ram_bar["value"] = ram

        self.disk.config(text="Lemez (C:): " + str(disk) + " %")
        self.disk_bar["value"] = disk

        ido = datetime.now().strftime("%H:%M:%S")
        self.ido.config(text="Utolsó frissítés: " + ido)

root = tk.Tk()
app = KMMonitor(root)
root.mainloop()