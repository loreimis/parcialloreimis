import tkinter as tk

def triangulo():
    def calcular():
        base = float(txt_base.get())
        altura = float(txt_altura.get())
        area = (base * altura) / 2
        lbl_resultado.config(text=f"Área: {area:.2f}")

    win = tk.Toplevel()
    win.title("Área del Triángulo")
    win.geometry("300x200")

    tk.Label(win, text="Base:").pack(pady=5)
    txt_base = tk.Entry(win)
    txt_base.pack()

    tk.Label(win, text="Altura:").pack(pady=5)
    txt_altura = tk.Entry(win)
    txt_altura.pack()

    tk.Button(win, text="Calcular", command=calcular).pack(pady=10)

    lbl_resultado = tk.Label(win, text="Área: ")
    lbl_resultado.pack(pady=5)
