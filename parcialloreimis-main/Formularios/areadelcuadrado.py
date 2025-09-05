import tkinter as tk

def cuadrado():
    def calcular():
        lado = float(txt_lado.get())
        area = lado ** 2
        lbl_resultado.config(text=f"Área: {area:.2f}")

    win = tk.Toplevel()
    win.title("Área del Cuadrado")
    win.geometry("300x150")

    tk.Label(win, text="Lado:").pack(pady=5)
    txt_lado = tk.Entry(win)
    txt_lado.pack()

    tk.Button(win, text="Calcular", command=calcular).pack(pady=10)

    lbl_resultado = tk.Label(win, text="Área: ")
    lbl_resultado.pack(pady=5)
