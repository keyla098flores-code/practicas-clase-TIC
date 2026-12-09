import tkinter as tk
from tkinter import messagebox
import math
def sumar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1+num2
    messagebox.showinfo("SUMA",f"Resultado:{res}")
def restar():
    num1=float(caja_num1.get())
    num2=float(caja_num2.get())
    res=num1-num2
    messagebox.showinfo("resta",f"resultado:{res}")
def raizprimernum():
    num1=float(caja_num1.get())
    res=math.sqrt(num1)
#crear ventana
ventana = tk.Tk()
ventana.title("calculadora")
etiqueta = tk.Label(ventana,text="Numero 1")
etiqueta.grid(row=0, column=0, padx=5, pady=2)
etiqueta=tk.Label(ventana,text="Numero 2")
etiqueta.grid(row=0, column=1, padx=10, pady=10)
#crear entradas de texto
caja_num1 = tk.Entry(ventana,width=20)
caja_num1.grid(row=1, column=0, padx=10, pady=10)
caja_num2 = tk.Entry(ventana,width=20)
caja_num2.grid(row=1, column=1, padx=10, pady=10)

#crear botones de operacion 
boton_sumar = tk.Button(ventana, text="sumar",
                        width=10, command=sumar)
boton_sumar.grid(row=2, column=0, padx=5, pady=5)
boton_resta=tk.Button(ventana,text="restar",
                        width=10, command=restar)
boton_resta.grid(row=2, column=1, padx=5, pady=5)
boton_raizprimernum=tk.Button(ventana,text="raizprimernum",
                              width=10, command=raizprimernum)
boton_raizprimernum.grid(row=2, column=2, padx=5, pady=5)

#iniciar la interfaz grafica
ventana.mainloop()