import tkinter as tk 
from tkinter import filedialog

def abrir_archivo():
    rutaArchivo = filedialog.askopenfile()

    print(rutaArchivo)


def cerrar_ventana():
    ventana.destroy()

def editar ():
    archivo = open("Hola1.txt", "w")
    archivo.write("Hola Sexto")
    archivo.close()

def ver_contenido ():
    archivo = open("Hola1.txt", "r")
    contenido = archivo.read()
    print(contenido)
    archivo.close()



ventana = tk.Tk()
ventana.geometry("500x300")

tk.Button(ventana, text = "Seleccionar archivo", command= abrir_archivo).pack()
tk.Button(ventana, text = "Cerrar Ventana", command = cerrar_ventana).pack()
tk.Button(ventana, text = "Editar", command = editar ).pack()
tk.Button(ventana, text  = "Ver contenido", command = ver_contenido).pack()

ventana.mainloop()
