import tkinter as tk
import math

def circulo():
    def calcular():
        radio = float(txt_radio.get())
        area = math.pi * (radio ** 2)
        lbl_resultado.config(text=f"Área: {area:.2f}")

    win = tk.Toplevel()
    win.title("Área del Círculo")
    win.geometry("300x150")

    tk.Label(win, text="Radio:").pack(pady=5)
    txt_radio = tk.Entry(win)
    txt_radio.pack()

    tk.Button(win, text="Calcular", command=calcular).pack(pady=10)

    lbl_resultado = tk.Label(win, text="Área: ")
    lbl_resultado.pack(pady=5)
