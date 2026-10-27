
import tkinter as tk

root = tk.Tk()
root.title("PC Monitor")
root.geometry("400x300")

app = tk.Frame(root)
app.pack(pady=20)

tk.Label(app, text="PC Monitor", font=("Arial", 18)).pack(pady=10)
tk.Label(app, text="CPU: -- %").pack(pady=5)
tk.Label(app, text="RAM: -- %").pack(pady=5)
tk.Label(app, text="Lemez: -- %").pack(pady=5)

tk.Button(app, text="Frissítés").pack(pady=15)

root.mainloop()
