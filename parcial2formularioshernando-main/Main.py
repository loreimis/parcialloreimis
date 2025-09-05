import tkinter as tk
from Formularios import circulo, cuadrado, rectangulo, triangulo

def abrir_circulo():
    circulo.circulo()

def abrir_cuadrado():
    cuadrado.cuadrado()

def abrir_rectangulo():
    rectangulo.rectangulo()

def abrir_triangulo():
    triangulo.triangulo()

# Ventana principal
root = tk.Tk()
root.title("Cálculo de Áreas")
root.geometry("300x250")

tk.Label(root, text="Seleccione el cálculo que desea realizar:", font=("Arial", 12)).pack(pady=15)

tk.Button(root, text="area del Círculo", width=20, command=abrir_circulo).pack(pady=5)
tk.Button(root, text="area del Cuadrado", width=20, command=abrir_cuadrado).pack(pady=5)
tk.Button(root, text="area del Rectángulo", width=20, command=abrir_rectangulo).pack(pady=5)
tk.Button(root, text="area del Triángulo", width=20, command=abrir_triangulo).pack(pady=5)

root.mainloop()
